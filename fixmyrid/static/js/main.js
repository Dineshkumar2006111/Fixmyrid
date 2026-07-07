// FixMyRide - main.js

// Auto-dismiss alerts after 4 seconds
document.addEventListener('DOMContentLoaded', function () {
  var alerts = document.querySelectorAll('.alert-dismissible');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      var bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      bsAlert.close();
    }, 4000);
  });

  // Geolocation button for "Find Mechanic" page
  var locateBtn = document.getElementById('use-current-location');
  if (locateBtn) {
    locateBtn.addEventListener('click', function () {
      if (!navigator.geolocation) {
        alert('Geolocation is not supported by your browser.');
        return;
      }
      locateBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span> Locating...';
      navigator.geolocation.getCurrentPosition(function (position) {
        document.getElementById('id_latitude').value = position.coords.latitude;
        document.getElementById('id_longitude').value = position.coords.longitude;
        document.getElementById('id_location').value =
          'Current location (' + position.coords.latitude.toFixed(4) + ', ' + position.coords.longitude.toFixed(4) + ')';
        locateBtn.innerHTML = '<i class="bi bi-geo-alt-fill me-1"></i> Location detected';
      }, function () {
        locateBtn.innerHTML = '<i class="bi bi-geo-alt-fill me-1"></i> Use current location';
        alert('Unable to fetch your location. Please type it manually.');
      });
    });
  }

  // Star rating widget
  var starLabels = document.querySelectorAll('.star-rating label');
  if (starLabels.length) {
    starLabels.forEach(function (label) {
      label.addEventListener('mouseenter', function () {
        highlightStars(label);
      });
    });
  }
});

function highlightStars(hoveredLabel) {
  var container = hoveredLabel.closest('.star-rating');
  var labels = Array.from(container.querySelectorAll('label'));
  var hoveredIndex = labels.indexOf(hoveredLabel);
  labels.forEach(function (label, idx) {
    label.classList.toggle('text-warning', idx <= hoveredIndex);
  });
}
