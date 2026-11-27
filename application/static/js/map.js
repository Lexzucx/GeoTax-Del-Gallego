(function () {
  const target = document.getElementById("geotax-map");
  const dataNode = document.getElementById("map-points-data");
  if (!target || !dataNode) return;

  if (!window.L) {
    target.innerHTML = '<div class="map-fallback">The interactive map library could not load. Check your internet connection and refresh this page.</div>';
    return;
  }

  const points = JSON.parse(dataNode.textContent || "[]");
  // Approximate map starting view only. These are not official municipal or parcel coordinates.
  const map = L.map(target, { scrollWheelZoom: false }).setView([13.93, 122.60], 13);
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);

  const colors = {
    "Verified": "#23866b",
    "For Review": "#d18a2f",
    "Needs Update": "#c45b68",
    "Archived": "#7b8491"
  };
  const markers = [];
  points.forEach((point) => {
    const color = colors[point.status] || "#23866b";
    const marker = L.circleMarker([point.lat, point.lng], {
      radius: 8, color: "#ffffff", weight: 2, fillColor: color, fillOpacity: 0.96
    }).addTo(map);
    const safe = (value) => String(value || "—").replace(/[&<>"']/g, (char) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
    }[char]));
    marker.bindPopup(
      `<div class="map-popup"><strong>${safe(point.parcel_id)}</strong><span>${safe(point.owner)}</span><small>${safe(point.barangay)} · ${safe(point.status)}</small><a href="${safe(point.url)}">Open property record →</a></div>`
    );
    markers.push(marker);
  });
  if (markers.length > 1) {
    const group = L.featureGroup(markers);
    map.fitBounds(group.getBounds().pad(0.22));
  } else if (markers.length === 1) {
    map.setView(markers[0].getLatLng(), 15);
  }
})();
