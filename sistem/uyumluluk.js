/**
 * Ege One UI 9.0 uyumluluk motoru.
 *
 * Girdi:
 *   sistem/ulke-verileri.json
 *   sistem/cihaz-verileri.json
 *
 * Bu modül bir firmware yükleyicisi değildir. Yalnızca veri kayıtlarını
 * sınıflandırır; model/CSC ve Samsung kaynak kanıtı olmayan kayıtları
 * doğrulanmış olarak göstermez.
 */

const STATUS_LABELS = Object.freeze({
  completed: "Resmî olarak tamamlandı",
  released: "Resmî olarak tamamlandı", // Eski veri biçimiyle geriye uyumluluk
  rolling_out: "Dağıtımda",
  announced: "Duyuruldu",
  unknown: "Bilinmiyor",
  not_supported: "Desteklenmiyor"
});

const OFFICIAL_SOURCE_HOSTS = new Set([
  "samsung.com",
  "samsungmobilepress.com",
  "news.samsung.com"
]);

function isOfficialSamsungUrl(value) {
  if (typeof value !== "string" || !value.trim()) return false;

  try {
    const url = new URL(value);
    const host = url.hostname.toLowerCase();
    return url.protocol === "https:" &&
      [...OFFICIAL_SOURCE_HOSTS].some(
        allowed => host === allowed || host.endsWith("." + allowed)
      );
  } catch {
    return false;
  }
}

function getSourceUrl(device) {
  return device.official_source_url ?? device.source_url ?? "";
}

function hasModelEvidence(device) {
  const sourceType = device.source_type;
  const sourceIsOfficial = sourceType === "samsung_official" ||
    isOfficialSamsungUrl(getSourceUrl(device));

  return Boolean(
    typeof device.model_code === "string" &&
    /^SM-[A-Z0-9]+$/.test(device.model_code.trim()) &&
    typeof device.csc === "string" &&
    /^[A-Z0-9]{3}$/.test(device.csc.trim()) &&
    typeof device.source_date === "string" &&
    /^20\\d{2}-\\d{2}-\\d{2}$/.test(device.source_date) &&
    isOfficialSamsungUrl(getSourceUrl(device)) &&
    sourceIsOfficial
  );
}

function normalizeStatus(status) {
  if (status === "released") return "completed";
  return Object.hasOwn(STATUS_LABELS, status) ? status : "unknown";
}

/**
 * Builds a normalized compatibility report.
 * Country records are not treated as device-level support evidence.
 */
export function buildCompatibility(countryData = {}, deviceData = {}) {
  const countryRows = Array.isArray(countryData.countries)
    ? countryData.countries
    : [];
  const deviceRows = Array.isArray(deviceData.devices)
    ? deviceData.devices
    : [];

  const countries = new Map(
    countryRows
      .filter(country => country && typeof country.slug === "string")
      .map(country => [country.slug, country])
  );

  const devices = deviceRows
    .filter(device => device && typeof device === "object")
    .map(device => {
      const countrySlug = device.country_slug ?? device.country_slug;
      const country = countries.get(countrySlug);
      const status = normalizeStatus(device.status);
      const evidenceValid = hasModelEvidence(device);

      return {
        ...device,
        country_slug: countrySlug ?? null,
        country_name:
          device.country_name ??
          country?.name ??
          device.country ??
          countrySlug ??
          "Bilinmeyen bölge",
        status,
        status_label: STATUS_LABELS[status],
        evidence_valid: evidenceValid,
        verified: evidenceValid &&
          (status === "completed" || status === "rolling_out")
      };
    });

  const summary = {
    country_count: countryRows.length,
    device_count: devices.length,
    verified_device_count: devices.filter(device => device.verified).length,
    announced_count: devices.filter(device => device.status === "announced").length,
    rolling_out_count: devices.filter(device => device.status === "rolling_out").length,
    completed_count: devices.filter(device => device.status === "completed").length,
    unknown_count: devices.filter(device => device.status === "unknown").length,
    unsupported_count: devices.filter(device => device.status === "not_supported").length
  };

  return {
    generated_at: new Date().toISOString(),
    source_generated_at: {
      countries: countryData.generated_at ?? null,
      devices: deviceData.generated_at ?? null
    },
    countries: [...countries.values()],
    devices,
    verified_devices: devices.filter(device => device.verified),
    unverified_devices: devices.filter(device => !device.verified),
    summary
  };
}

export { STATUS_LABELS, isOfficialSamsungUrl, hasModelEvidence };
