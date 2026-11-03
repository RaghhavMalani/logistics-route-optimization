import assert from "node:assert/strict";
import { randomUUID } from "node:crypto";
import { chromium, expect } from "@playwright/test";

const origin = process.env.PORTWATCH_PANEL_ORIGIN ?? "http://127.0.0.1:4257";
const api = process.env.PORTWATCH_PANEL_API ?? "http://127.0.0.1:9293/api";
const originUrl = new URL(origin);
const apiUrl = new URL(api);
const local = [originUrl, apiUrl].every((url) => ["127.0.0.1", "localhost"].includes(url.hostname));
if (!local) {
  const sha = process.env.PORTWATCH_PANEL_EXPECTED_SHA;
  const previewHost = /^india-portwatch-[a-z0-9]+-flash2404s-projects[.]vercel[.]app$/;
  if (!sha || !/^[a-f0-9]{40}$/.test(sha) || originUrl.protocol !== "https:" ||
      !previewHost.test(originUrl.hostname) || apiUrl.origin !== originUrl.origin || apiUrl.pathname !== "/api") {
    throw new Error("Set an exact SHA and a same-origin API on a generated isolated preview.");
  }
  const [health, release] = await Promise.all([
    fetch(api + "/health").then((response) => response.json()),
    fetch(origin + "/release.json").then((response) => response.json()),
  ]);
  assert.equal(health.artifact.applicationSha, sha);
  assert.equal(health.release.provider.serviceId, "c7dfe1db-2fd0-4c24-8a59-dde1d34239c2");
  assert.equal(release.applicationSha, sha);
  assert.equal(release.scope, "INTEGRATED_PREVIEW_ONLY");
}
const browser = await chromium.launch();
const inbox = (page) => page.getByTestId("handoff-inbox");
const row = (page, state) => inbox(page).locator(`[data-state="${state}"]`);
const open = (page, path) => page.goto(origin + path, { waitUntil: "domcontentloaded" });

async function call(path, token, body, expected = 200) {
  const res = await fetch(api + path, {
    method: body ? "POST" : "GET",
    headers: { "Content-Type": "application/json", ...(token ? { Authorization: `Bearer ${token}` } : {}) },
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json();
  assert.equal(res.status, expected, JSON.stringify(data));
  return data;
}

async function switchRole(token, role) {
  return call("/demo/role", token, { role });
}

async function attach(page, session) {
  await page.addInitScript((stored) => {
    for (const storage of [localStorage, sessionStorage]) {
      if (!storage.getItem("portwatch.session.v1")) {
        storage.setItem("portwatch.session.v1", JSON.stringify(stored));
        storage.setItem("portwatch.viewAs.v1", JSON.stringify(stored.user.role));
      }
    }
  }, session);
}

async function role(page, name) {
  await page.getByRole("button", { name: /Demo role/i }).click();
  await page.getByRole("menuitem", { name }).click();
}

async function run(width, height) {
  const settings = { viewport: { width, height }, reducedMotion: "reduce" };
  const context = await browser.newContext(settings);
  const observer = await browser.newContext({
    ...settings,
    ...(process.env.PORTWATCH_PANEL_VIDEO_DIR
      ? { recordVideo: { dir: process.env.PORTWATCH_PANEL_VIDEO_DIR, size: { width, height } } }
      : {}),
  });
  try {
    const companyPage = await context.newPage();
    companyPage.setDefaultTimeout(30_000);
    console.log(`Starting ${width}×${height}`);
    await open(companyPage, "/login");
    const login = companyPage.waitForResponse((response) => response.url().endsWith("/demo/session") && response.ok());
    await companyPage.getByRole("button", { name: "Company demo", exact: true }).click();
    const { accessToken: token } = await (await login).json();
    await expect(inbox(companyPage)).toBeVisible({ timeout: 20_000 });
    const base = "/demo/terminal";
    const scenario = await call(base + "/demonstrations/select", token, {
      scenarioId: "S10", requestId: randomUUID(), acknowledged: true,
    });
    const problem = scenario.problem;
    assert(problem, JSON.stringify(scenario));
    const choice = problem.options.find((option) => option.status === "FEASIBLE" && /10(?:\.0)? kn/i.test(option.label));
    assert(choice, JSON.stringify(problem.options.map(({ label, status }) => ({ label, status }))));
    const decision = base + "/decisions/problems/" + problem.decisionId;
    await call(decision + "/transition", token, { target: "REVIEWED" });

    // One demo token has one server role. The second context observes the same
    // visitor after the server role is returned to Port, with no page reload.
    const portSession = await switchRole(token, "PORT_AUTHORITY");
    const portPage = await observer.newPage();
    portPage.setDefaultTimeout(30_000);
    await attach(portPage, portSession);
    await open(portPage, "/port/overview");
    await portPage.bringToFront();
    let receiptAt;
    portPage.on("response", async (response) => {
      if (response.url().endsWith("/handoffs") && response.request().method() === "GET") {
        const received = performance.now();
        const result = await response.json().catch(() => null);
        if (!receiptAt && result?.items?.some((item) => item.state === "COMPANY_PROPOSED")) {
          receiptAt = received;
        }
      }
    });
    await expect(inbox(portPage)).toContainText("Company proposals for arrivals", { timeout: 20_000 });
    await expect(portPage.getByRole("tab", { name: "State", exact: true })).toBeVisible({ timeout: 20_000 });
    await switchRole(token, "SHIPPING_COMPANY");
    await call(decision + "/transition", token, { target: "APPROVED", optionId: choice.optionId });
    const started = performance.now();
    await switchRole(token, "PORT_AUTHORITY");
    const projected = await call(base + "/handoffs", token);
    assert.equal(projected.items[0]?.state, "COMPANY_PROPOSED");
    assert.equal(await portPage.evaluate(() => document.visibilityState), "visible");

    await expect(row(portPage, "COMPANY_PROPOSED")).toContainText("PW Meridian", { timeout: 20_000 });
    await expect(inbox(portPage)).toContainText("Needs your action", { timeout: 20_000 });
    await expect(portPage.getByLabel("1 handoffs need action").first()).toBeVisible();
    assert(receiptAt, "No polling response carried the proposal");
    const receiptMs = Math.round(receiptAt - started);
    await expect(inbox(portPage).getByRole("status")).toContainText("New proposal");
    const twin = await call(base + "/port-twin/INPRT", token);
    assert(twin.calls.some((call) => call.vessel_id === "PWD-001" && call.company_proposal));
    console.log(`Port received the proposal without reloading (${receiptMs} ms)`);
    await switchRole(token, "SHIPPING_COMPANY");
    await open(companyPage, "/company/overview");
    await expect(row(companyPage, "COMPANY_PROPOSED")).toContainText("With Port for review");
    await expect(inbox(companyPage)).toContainText("Waiting on others");
    await switchRole(token, "PORT_AUTHORITY");
    await row(portPage, "COMPANY_PROPOSED").getByRole("link", { name: "Review proposal" }).click();
    assert.equal(new URL(portPage.url()).searchParams.get("proposal"), problem.decisionId);
    const reviewPanel = portPage.getByTestId("current-proposal-review");
    const reviewing = portPage.waitForResponse((response) => response.url().endsWith("/current-proposals/review") && response.ok());
    await reviewPanel.getByRole("button", { name: "Review Company weather proposal" }).click();
    const review = await (await reviewing).json();
    const portDecision = base + "/decisions/problems/" + review.decisionId;
    await call(portDecision + "/transition", token, { target: "REVIEWED" });
    await call(portDecision + "/transition", token, { target: "APPROVED", optionId: choice.optionId });
    const issued = await call(portDecision + "/handoff", token, {});
    const advisoryId = issued.advisories[0].advisoryId;
    const advisory = base + "/advisories/" + advisoryId;
    await call(advisory + "/transition", token, { target: "under_review" });
    await call(advisory + "/transition", token, { target: "issued" });

    await role(portPage, /Vessel Bridge/);
    await open(portPage, "/vessel/overview");
    await expect(inbox(portPage)).toContainText("Needs your action", { timeout: 20_000 });
    await row(portPage, "ISSUED_TO_VESSEL").getByRole("link", { name: "Open advisory" }).click();
    assert.equal(new URL(portPage.url()).searchParams.get("advisory"), advisoryId);
    const card = portPage.getByTestId("advisory-card");
    await card.getByTestId("advisory-action-acknowledged").click();
    await card.getByTestId("advisory-action-accepted").click();
    await expect(card).toContainText(/accepted/i);
    console.log("Bridge accepted the exact advisory");

    await role(portPage, /Port Authority/);
    await open(portPage, "/port/overview");
    await expect(row(portPage, "ACCEPTED").locator("time")).toBeVisible({ timeout: 20_000 });
    await role(portPage, /Fleet Command/);
    await open(portPage, "/company/overview");
    await expect(row(portPage, "ACCEPTED")).toContainText("Accepted");
    await role(portPage, /Port Authority/);
    await open(portPage, "/port/overview");
    await row(portPage, "ACCEPTED").getByRole("link", { name: "Record outcome" }).click();
    await portPage.getByRole("button", { name: "Run frozen demo outcome" }).click();
    await expect(portPage.getByTestId("current-demo-outcome")).toContainText("SIMULATED_DEMO_OUTCOME");

    for (const [name, path] of [
      [null, "/port/overview"], [/Fleet Command/, "/company/overview"],
      [/Vessel Bridge/, "/vessel/overview"], [/National/, "/admin/radar"],
    ]) {
      if (name) await role(portPage, name);
      await open(portPage, path);
      await inbox(portPage).getByText(/^Done/).click();
      await expect(row(portPage, "OUTCOME_RECORDED")).toContainText("SIMULATED");
    }
    for (const [role, link, unavailable] of [
      ["SHIPPING_COMPANY", `/company/advisories?advisory=${advisoryId}`, "Advisory not available"],
      ["VESSEL_OPERATOR", `/vessel/advisories?advisory=${advisoryId}`, "Advisory not available"],
      ["PORT_AUTHORITY", `/port/advisories?proposal=${problem.decisionId}`, "Proposal not available"],
    ]) {
      const outsider = await call("/demo/session", null, { role });
      assert.deepEqual((await call(base + "/handoffs", outsider.accessToken)).items, []);
      await call(advisory, outsider.accessToken, undefined, 404);
      const privateContext = await browser.newContext(settings);
      try {
        const page = await privateContext.newPage();
        await attach(page, outsider);
        await open(page, link);
        await expect(page.getByText(unavailable, { exact: false })).toBeVisible({ timeout: 20_000 });
      } finally {
        await privateContext.close();
        await call("/demo/logout", outsider.accessToken, {});
      }
    }
    await call("/handoffs", null, undefined, 401);
    await call("/demo/logout", token, {});
    console.log(`Workflow complete at ${width}×${height} ${advisoryId}`);
    assert(receiptMs <= 10_000, `Proposal feed took ${receiptMs} ms`);
    console.log(`PASS ${width}×${height} ${advisoryId}`);
  } finally {
    await context.close();
    await observer.close();
  }
}

const failures = [];
try {
  for (const [width, height] of [[1920, 1080], [1280, 720]]) {
    try {
      await run(width, height);
    } catch (error) {
      failures.push(error);
      console.error(`FAIL ${width}×${height}`, error.message);
    }
  }
} finally {
  await browser.close();
}
if (failures.length) throw new AggregateError(failures, "Panel acceptance failed");
