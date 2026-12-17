import test from "node:test";
import assert from "node:assert/strict";
import {
  buildCompatibility,
  hasModelEvidence,
  isOfficialSamsungUrl
} from "../sistem/uyumluluk.js";

const validDevice = {
  device_name: "Galaxy Example",
  model_code: "SM-S999B",
  csc: "TUR",
  one_ui_version: "9.0",
  status: "completed",
  official_source_url: "https://www.samsung.com/tr/support/"
};

test("accepts HTTPS URLs on official Samsung domains", () => {
  assert.equal(isOfficialSamsungUrl("https://www.samsung.com/tr/"), true);
  assert.equal(isOfficialSamsungUrl("https://news.samsung.com/global/"), true);
  assert.equal(isOfficialSamsungUrl("http://www.samsung.com/"), false);
  assert.equal(isOfficialSamsungUrl("https://samsung.com.attacker.example/"), false);
  assert.equal(isOfficialSamsungUrl("https://example.com/samsung.com"), false);
});

test("requires model code, CSC and official source", () => {
  assert.equal(hasModelEvidence(validDevice), true);
  assert.equal(hasModelEvidence({ ...validDevice, model_code: "" }), false);
  assert.equal(hasModelEvidence({ ...validDevice, csc: "" }), false);
  assert.equal(hasModelEvidence({ ...validDevice, official_source_url: "https://example.com" }), false);
});

test("does not mark a record verified without Samsung evidence", () => {
  const report = buildCompatibility(
    { countries: [{ slug: "turkiye", name: "Türkiye" }] },
    { devices: [{ ...validDevice, official_source_url: "https://example.com", country_slug: "turkiye" }] }
  );

  assert.equal(report.summary.country_count, 1);
  assert.equal(report.summary.device_count, 1);
  assert.equal(report.verified_devices.length, 0);
  assert.equal(report.unverified_devices.length, 1);
  assert.equal(report.devices[0].status_label, "Resmî olarak tamamlandı");
});

test("normalizes legacy released status and preserves announced as unverified", () => {
  const report = buildCompatibility(
    { countries: [] },
    { devices: [
      { ...validDevice, status: "released" },
      { ...validDevice, status: "announced" }
    ] }
  );

  assert.equal(report.devices[0].status, "completed");
  assert.equal(report.devices[0].verified, true);
  assert.equal(report.devices[1].status_label, "Duyuruldu");
  assert.equal(report.devices[1].verified, false);
});

test("handles missing catalogs and unknown statuses safely", () => {
  const report = buildCompatibility({}, { devices: [{ status: "unexpected" }] });
  assert.equal(report.summary.country_count, 0);
  assert.equal(report.summary.device_count, 1);
  assert.equal(report.devices[0].status, "unknown");
  assert.equal(report.devices[0].verified, false);
});
