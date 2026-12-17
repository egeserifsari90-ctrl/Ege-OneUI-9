/**
 * Ege One UI 9.0 country/device data linker.
 * Run in browser or Node.js with JSON files fetched/imported by the caller.
 * It does not scrape country Markdown; the JSON files are the structured source.
 */
export function buildCompatibility(countryData, deviceData) {
  const countries = new Map((countryData?.countries ?? []).map(c => [c.slug, c]));
  const devices = (deviceData?.devices ?? []).map(device => {
    const country = countries.get(device.country_slug);
    const evidenceValid = Boolean(
      device.model_code &&
      device.csc &&
      device.source_url &&
      device.source_type === "samsung_official"
    );
    return {
      ...device,
      country_name: country?.name ?? device.country_slug ?? "Unknown",
      verified: evidenceValid && device.status === "released"
    };
  });
  return {
    generated_at: new Date().toISOString(),
    countries: [...countries.values()],
    devices,
    verified_devices: devices.filter(d => d.verified),
    unverified_devices: devices.filter(d => !d.verified)
  };
}
