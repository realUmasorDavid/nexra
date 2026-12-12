(() => {
  const consentPanel = document.querySelector("[data-analytics-consent]");
  if (!consentPanel) return;

  const measurementId = consentPanel.dataset.measurementId;
  const storageKey = "nexra_analytics_consent";
  const showPanel = () => consentPanel.classList.remove("hidden");
  const hidePanel = () => consentPanel.classList.add("hidden");

  window.nexra = window.nexra || {};
  window.nexra.trackEvent = (name, parameters) => {
    let consent = null;
    try {
      consent = localStorage.getItem(storageKey);
    } catch {
      return;
    }

    if (consent === "granted" && typeof window.gtag === "function") {
      window.gtag("event", name, parameters);
    }
  };

  const startAnalytics = () => {
    if (window.nexraAnalyticsLoaded) return;

    window.dataLayer = window.dataLayer || [];
    window.gtag = function () {
      window.dataLayer.push(arguments);
    };
    window.gtag("js", new Date());
    window.gtag("config", measurementId, {
      page_location: window.location.origin + window.location.pathname,
      page_referrer: document.referrer ? new URL(document.referrer).origin : "",
    });

    const script = document.createElement("script");
    script.async = true;
    script.src =
      "https://www.googletagmanager.com/gtag/js?id=" +
      encodeURIComponent(measurementId);
    document.head.appendChild(script);
    window.nexraAnalyticsLoaded = true;
  };

  const saveConsent = (consent) => {
    try {
      localStorage.setItem(storageKey, consent);
    } catch {
      // Keep the choice for this page load; analytics remains off on later pages.
    }

    if (consent === "granted") startAnalytics();
    else if (window.gtag) {
      window.gtag("consent", "update", { analytics_storage: "denied" });
    }
    hidePanel();
  };

  let savedConsent = null;
  try {
    savedConsent = localStorage.getItem(storageKey);
  } catch {
    // Without stored consent, ask again on the next visit.
  }

  if (savedConsent === "granted") startAnalytics();
  else if (savedConsent !== "denied") showPanel();

  consentPanel
    .querySelector("[data-analytics-accept]")
    .addEventListener("click", () => saveConsent("granted"));
  consentPanel
    .querySelector("[data-analytics-decline]")
    .addEventListener("click", () => saveConsent("denied"));

  document
    .querySelector("[data-cookie-preferences]")
    ?.addEventListener("click", showPanel);
})();
