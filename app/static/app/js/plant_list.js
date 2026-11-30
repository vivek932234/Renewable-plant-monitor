
document.addEventListener('DOMContentLoaded', function () {

    // Search and filter elements
    const searchInput = document.getElementById('plantSearch');
    const typeFilter = document.getElementById('plantTypeFilter');
    const rows = document.querySelectorAll('[data-plant-row]');
    const noResults = document.getElementById('no-results');

    // Delete confirmation
    const deleteForms = document.querySelectorAll('.delete-form');

    deleteForms.forEach(function (form) {
        form.addEventListener('submit', function (event) {

            const confirmed = confirm(
                'Are you sure you want to delete this plant?'
            );

            if (!confirmed) {
                event.preventDefault();
            }
        });
    });

    // Validate search elements
    if (!searchInput || !typeFilter || !noResults) {
        console.error('Plant search elements not found.');
        return;
    }

    // Live search and filtering
    function filterPlants() {

        const searchValue = searchInput.value.toLowerCase().trim();
        const selectedType = typeFilter.value;

        let visibleCount = 0;

        rows.forEach(function (row) {

            const name = row.dataset.name || '';
            const location = row.dataset.location || '';
            const type = row.dataset.type || '';

            const matchesSearch =
                name.includes(searchValue) ||
                location.includes(searchValue);

            const matchesType =
                selectedType === 'ALL' || type === selectedType;

            if (matchesSearch && matchesType) {
                row.style.display = '';
                visibleCount++;
            } else {
                row.style.display = 'none';
            }
        });

        noResults.style.display =
            visibleCount === 0 ? '' : 'none';
    }

    searchInput.addEventListener('input', filterPlants);
    typeFilter.addEventListener('change', filterPlants);

});
