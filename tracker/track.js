(function () {
  var script = document.currentScript;
  var siteId = script.getAttribute("data-site-id");
  var endpoint = script.getAttribute("data-endpoint") || "http://localhost:8000/collect";

  if (!siteId) {
    console.warn("Pico Analyzer: missing data-site-id attribute");
    return;
  }

  var payload = {
    site_id: siteId,
    page_url: window.location.href,
    referrer: document.referrer || null,
  };

  navigator.sendBeacon(endpoint, new Blob([JSON.stringify(payload)], { type: "application/json" }));
})();