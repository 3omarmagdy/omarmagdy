(function () {
  "use strict";

  var target = document.getElementById("featured-campaign");
  if (!target) return;
  var metricEn = {
    "محادثات بدأت": "Messaging conversations started", "محادثات بدأت (Messaging)": "Messaging conversations started",
    "تكلفة المحادثة": "Cost per messaging conversation", "إجمالي الإنفاق": "Total spend", "الميزانية": "Budget",
    "مشتريات من الموقع": "Website purchases", "تكلفة المشتراة": "Cost per purchase", "تكلفة المشترى": "Cost per purchase",
    "عملاء محتملين (Leads)": "Leads", "تكلفة العميل المحتمل": "Cost per lead", "التكلفة": "Cost",
    "متابعين جدد": "New followers", "تكلفة المتابع": "Cost per follower", "مشاهدات": "Views",
    "تفاعلات على المحتوى": "Content engagements", "تفاعلات": "Engagements", "تكلفة التفاعل": "Cost per engagement",
    "زيارات ملف الصفحة": "Page profile visits", "تكلفة الزيارة": "Cost per visit", "نقرات على الرابط": "Link clicks",
    "تكلفة النقرة": "Cost per click", "النقرات": "Clicks", "تكلفة النتيجة": "Cost per result", "تكلفة التحويل": "Cost per conversion",
    "الإضافات للعربة": "Adds to cart", "الإضافات": "Adds", "تكلفة الإضافة": "Cost per add", "الحجوزات": "Bookings",
    "تكلفة الحجز": "Cost per booking", "العملاء المؤهلين": "Qualified leads", "الزيارات": "Visits", "الطلبات": "Orders",
    "تكلفة الطلب": "Cost per order", "التسجيلات": "Sign-ups", "تكلفة التسجيل": "Cost per sign-up",
    "العملاء المتوقعين": "Prospects", "حالات جديدة": "New cases"
  };
  var categoryEn = {
    "🩺 القطاع الطبي": "Medical", "🛍️ التجارة الإلكترونية": "E-commerce", "📈 حملات عامة وحجم كبير": "High-volume campaigns",
    "💄 التجميل والعناية": "Beauty and care", "💍 المناسبات والأفراح": "Events and weddings",
    "🏡 العقارات — السوق السعودي": "Real estate, Saudi market", "🏘️ العقارات — السوق المصري": "Real estate, Egyptian market",
    "🍽️ المطاعم والأطعمة": "Restaurants and food", "✈️ السفر والسياحة": "Travel and tourism", "👶 الأطفال والأمومة": "Kids and maternity"
  };
  // English translations of client quotes stored in Arabic in the data file.
  var quoteEn = {
    "ارقامك بتزيد — ASC - UGC2 حملة كويسة جداً 1.3K مشتريات من الموقع والتكلفة منخفضة": "Your numbers keep growing. ASC - UGC2 is a very good campaign: 1.3K purchases from the site and the cost is low.",
    "صاحب متجر ASC": "ASC store owner", "تجارة إلكترونية": "E-commerce"
  };
  function tr(map, value) { return map[value] || value; }

  fetch("data/campaign-inventory.json", { cache: "no-cache" })
    .then(function (response) {
      if (!response.ok) throw new Error("Inventory request failed");
      return response.json();
    })
    .then(function (inventory) {
      var record = (inventory.campaignRecords || []).find(function (item) {
        return item.featured && item.caseStudyStatus !== "duplicate";
      });
      if (!record) {
        target.remove();
        return;
      }

      target.replaceChildren();
      target.setAttribute("aria-busy", "false");
      var copy = document.createElement("div");
      copy.className = "campaign-feature-copy";
      var label = document.createElement("span");
      var title = document.createElement("h4");
      var quote = document.createElement("blockquote");
      var attribution = document.createElement("p");
      var link = document.createElement("a");
      var testimonial = (record.relatedTestimonials || [])[0];

      label.className = "case-kicker";
      label.textContent = (record.caseStudyStatus === "partial" ? "Documented campaign record" : "Ads Manager screenshot") + " · " + tr(categoryEn, record.category || record.industry || "");
      title.textContent = record.title;
      copy.append(label, title);
      var metrics = (record.metrics || []).filter(function (metric) { return metric.label && metric.value; });
      if (metrics.length) {
        var metricsLabel = document.createElement("p");
        metricsLabel.className = "feature-evidence-label";
        metricsLabel.textContent = "Documented campaign metrics";
        var metricGrid = document.createElement("div");
        metricGrid.className = "campaign-feature-metrics";
        metrics.forEach(function (metric) {
          var item = document.createElement("div");
          item.className = "campaign-feature-metric" + (metric.label === record.primaryMetric ? " campaign-feature-metric-primary" : "");
          var value = document.createElement("strong");
          value.textContent = metric.value;
          var metricName = document.createElement("span");
          metricName.textContent = tr(metricEn, metric.label);
          item.append(value, metricName);
          metricGrid.appendChild(item);
        });
        copy.append(metricsLabel, metricGrid);
      }
      if (testimonial) {
        var testimonialLabel = document.createElement("p");
        testimonialLabel.className = "feature-evidence-label";
        testimonialLabel.textContent = "Related client feedback";
        quote.textContent = tr(quoteEn, testimonial.quote);
        attribution.textContent = [tr(quoteEn, testimonial.author), tr(quoteEn, testimonial.role)].filter(Boolean).join(" · ") + (quoteEn[testimonial.quote] ? " · translated from Arabic" : "");
        copy.append(testimonialLabel, quote, attribution);
      }
      if (!record.dateRange || !record.metricContext) {
        var contextNote = document.createElement("p");
        contextNote.className = "campaign-feature-note";
        contextNote.textContent = "Reporting period and attribution are not stated in the available portfolio record.";
        copy.appendChild(contextNote);
      }
      link.href = "case-study.html?id=" + encodeURIComponent(record.id);
      link.className = "text-link";
      link.textContent = record.caseStudyStatus === "full" ? "Read full case study" : "View campaign record";
      target.append(copy, link);
    })
    .catch(function () { target.remove(); });
})();
