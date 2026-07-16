fetch(chrome.runtime.getURL('safe_domains.json'))
    .then(response => response.json())
    .then(safeDomains => {
        chrome.tabs.query({ active: true, currentWindow: true }, function(tabs) {
            let currentTab = tabs[0];
            let url = currentTab.url;
            let urlObj = new URL(url);
            let domain = urlObj.hostname.replace('www.', '');
            let ipPattern = /^([0-9]{1,3}\.){3}[0-9]{1,3}$/;
            let domainParts = urlObj.pathname.split('/');

            let statusEl = document.getElementById("scan-status");
            document.getElementById("status-domain").textContent = domain;
            statusEl.classList.remove("is-analyzing");

            if (safeDomains.includes(domain)) {
                document.getElementById("global-status").innerText = "Website is safe";
                statusEl.classList.add("is-safe");
                return;
            } else {
                document.getElementById("global-status").innerText = "Website is not safe";
                statusEl.classList.add("is-danger");
            }

            if (domainParts.length >= 5) {
                document.getElementById("alert-directories").classList.add("visible");
            }

            if (ipPattern.test(domain)) {
                document.getElementById("alert-ip").classList.add("visible");
            }
        });
    })
    .catch(error => {
        document.getElementById("global-status").innerText = "Error: " + error.message;
        console.error("Phishing Detector error:", error);
    });