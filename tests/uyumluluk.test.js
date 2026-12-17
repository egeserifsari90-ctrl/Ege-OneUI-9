import test from "node:test";
import assert from "node:assert/strict";
import { buildCompatibility, hasModelEvidence, isOfficialSamsungUrl } from "../sistem/uyumluluk.js";

const valid = {
  device_name: "Galaxy Example", model_code: "SM-S999B", csc: "TUR",
  one_ui_version: "9.0", status: "completed",
  official_source_url: "https://www.samsung.com/tr/support/",
  source_type: "samsung_official",
  source_date: "2026-12-17", source_type: "samsung_official", country_slug: "turkiye"
};

test("only accepts HTTPS Samsung domains", () => {
  assert.equal(isOfficialSamsungUrl("https://www.samsung.com/tr/"), true);
  assert.equal(isOfficialSamsungUrl("https://news.samsung.com/global/"), true);
  assert.equal(isOfficialSamsungUrl("http://www.samsung.com/"), false);
  assert.equal(isOfficialSamsungUrl("https://samsung.com.attacker.example/"), false);
});

test("requires model code, CSC, official source and date", () => {
  assert.equal(hasModelEvidence(valid), true);
  assert.equal(hasModelEvidence({...valid, model_code: ""}), false);
  assert.equal(hasModelEvidence({...valid, csc: ""}), false);
  assert.equal(hasModelEvidence({...valid, source_date: ""}), false);
  assert.equal(hasModelEvidence({...valid, official_source_url: "https://example.com"}), false);
});

test("rejects non-Samsung evidence", () => {
  const report = buildCompatibility({countries:[{slug:"turkiye"}]}, {devices:[{...valid, official_source_url:"https://example.com"}]});
  assert.equal(report.verified_devices.length, 0);
  assert.equal(report.unverified_devices.length, 1);
});

test("preserves legacy statuses and keeps announcements unverified", () => {
  const report = buildCompatibility({}, {devices:[
    {...valid, status:"released"}, {...valid, status:"announced"}
  ]});
  assert.equal(report.devices[0].status, "completed");
  assert.equal(report.devices[0].verified, true);
  assert.equal(report.devices[1].verified, false);
});

test("unknown and unsupported statuses are not verified", () => {
  const report = buildCompatibility({}, {devices:[
    {...valid, status:"unexpected"}, {...valid, status:"not_supported"}
  ]});
  assert.equal(report.devices[0].status, "unknown");
  assert.equal(report.devices[0].verified, false);
  assert.equal(report.devices[1].verified, false);
});
