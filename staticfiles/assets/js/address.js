// Address data cache - shared between both address sections
let addressData = {
    provinces: null,
    districts: null,
    communes: null,
    villages: null
};

function waitForJsYaml(maxAttempts = 10, interval = 100) {
    return new Promise((resolve, reject) => {
        let attempts = 0;
        
        const checkJsYaml = () => {
            attempts++;
            if (typeof jsyaml !== 'undefined') {
                resolve(jsyaml);
            } else if (attempts >= maxAttempts) {
                reject(new Error('jsyaml not loaded after maximum attempts'));
            } else {
                setTimeout(checkJsYaml, interval);
            }
        };
        
        checkJsYaml();
    });
}

// 1. Helper to fetch and parse YAML
async function fetchYaml(fileName) {
    try {
        // Wait for jsyaml
        if (typeof jsyaml === 'undefined') {
            console.error('jsyaml not loaded');
            return null;
        }
        
        const response = await fetch(`/static/assets/data/${fileName}`);
        if (!response.ok) {
            console.warn(`File not found: ${fileName}`);
            return null;
        }
        const text = await response.text();
        return jsyaml.load(text);
    } catch (e) {
        console.error(`Error loading ${fileName}:`, e);
        return null;
    }
}


// 2. Specialized Populate function for Province
function populateProvinceDropdown(selectEl, data) {
    if (!selectEl || !data || !data.provinces) return;

    selectEl.innerHTML = '<option value="" selected disabled>Select Province...</option>';

    const provinceEntries = Object.entries(data.provinces);

    provinceEntries.forEach(([id, details]) => {
        const provinceName = details.name.km + " (" + details.name.latin + ")";
        const option = new Option(provinceName, id);
        selectEl.add(option);
    });
}

// 3. Generic function to reset dependent dropdowns
function resetDependentDropdowns(districtSelect, communeSelect, villageSelect) {
    districtSelect.innerHTML = '<option selected disabled value="">Select District...</option>';
    districtSelect.disabled = true;
    communeSelect.innerHTML = '<option selected disabled value="">Select Commune...</option>';
    communeSelect.disabled = true;
    villageSelect.innerHTML = '<option selected disabled value="">Select Village...</option>';
    villageSelect.disabled = true;
}

// 4. Function to populate District dropdown based on province
async function populateDistricts(provinceId, districtSelectId, communeSelectId, villageSelectId) {
    const districtSelect = document.getElementById(districtSelectId);
    const communeSelect = document.getElementById(communeSelectId);
    const villageSelect = document.getElementById(villageSelectId);

    // Clear and disable dependent dropdowns
    resetDependentDropdowns(districtSelect, communeSelect, villageSelect);

    if (!provinceId) {
        return;
    }

    // Load districts data if not cached
    if (!addressData.districts) {
        addressData.districts = await fetchYaml('districts.yml');
    }

    if (!addressData.districts || !addressData.districts.districts) {
        console.error("Districts data not loaded properly");
        return;
    }

    districtSelect.disabled = false;

    // Get province code (2 digits)
    const provinceCode = provinceId.toString().padStart(2, '0').slice(0, 2);
    console.log(`Filtering districts for province code: ${provinceCode}`);

    // Filter districts by province code (first 2 digits of district ID)
    const districtEntries = Object.entries(addressData.districts.districts);
    const filteredDistricts = districtEntries.filter(([districtId, district]) =>
        districtId.toString().startsWith(provinceCode)
    );

    console.log(`Found ${filteredDistricts.length} districts for province ${provinceId}`);

    if (filteredDistricts.length === 0) {
        console.warn("No districts found for this province. Checking data structure:");
        console.log("Available district IDs:", districtEntries.map(([id]) => id).slice(0, 10));
    }

    filteredDistricts.forEach(([id, district]) => {
        const districtName = district.name.km + " (" + district.name.latin + ")";
        const option = new Option(districtName, id);
        districtSelect.add(option);
    });
}

// 5. Function to populate Commune dropdown based on district
async function populateCommunes(districtId, communeSelectId, villageSelectId) {
    const communeSelect = document.getElementById(communeSelectId);
    const villageSelect = document.getElementById(villageSelectId);

    // Clear and disable dependent dropdowns
    communeSelect.innerHTML = '<option selected disabled value="">Select Commune...</option>';
    communeSelect.disabled = true;
    villageSelect.innerHTML = '<option selected disabled value="">Select Village...</option>';
    villageSelect.disabled = true;

    if (!districtId) {
        return;
    }

    // Load communes data if not cached
    if (!addressData.communes) {
        addressData.communes = await fetchYaml('communes.yml');
    }

    if (!addressData.communes || !addressData.communes.communes) {
        console.error("Communes data not loaded properly");
        return;
    }

    communeSelect.disabled = false;

    // Get district code (4 digits) - For Cambodia, district ID is typically 4 digits
    const districtCode = districtId.toString().padStart(4, '0').slice(0, 4);
    console.log(`Filtering communes for district code: ${districtCode}`);

    // Filter communes by matching first 4 digits of commune ID
    const communeEntries = Object.entries(addressData.communes.communes);
    const filteredCommunes = communeEntries.filter(([communeId, commune]) => {
        // Commune ID should start with district code (first 4 digits)
        return communeId.toString().startsWith(districtCode);
    });

    console.log(`Found ${filteredCommunes.length} communes for district ${districtId}`);

    if (filteredCommunes.length === 0) {
        console.warn("No communes found for this district. Checking data structure:");
        console.log("Available commune IDs:", communeEntries.map(([id]) => id).slice(0, 10));
        console.log("Looking for communes starting with:", districtCode);
    }

    filteredCommunes.forEach(([id, commune]) => {
        const communeName = commune.name.km + " (" + commune.name.latin + ")";
        const option = new Option(communeName, id);
        communeSelect.add(option);
    });
}

// 6. Function to populate Village dropdown based on commune
async function populateVillages(communeId, villageSelectId) {
    const villageSelect = document.getElementById(villageSelectId);

    villageSelect.innerHTML = '<option selected disabled value="">Select Village...</option>';
    villageSelect.disabled = true;

    if (!communeId) {
        return;
    }

    // Load villages data if not cached
    if (!addressData.villages) {
        addressData.villages = await fetchYaml('villages.yml');
    }

    if (!addressData.villages || !addressData.villages.villages) {
        console.error("Villages data not loaded properly");
        return;
    }

    villageSelect.disabled = false;

    // Get commune code (6 digits)
    const communeCode = communeId.toString().padStart(6, '0').slice(0, 6);
    console.log(`Filtering villages for commune code: ${communeCode}`);

    // Filter villages by matching first 6 digits of village ID
    const villageEntries = Object.entries(addressData.villages.villages);
    const filteredVillages = villageEntries.filter(([villageId, village]) => {
        // Village ID should start with commune code (first 6 digits)
        return villageId.toString().startsWith(communeCode);
    });

    console.log(`Found ${filteredVillages.length} villages for commune ${communeId}`);

    if (filteredVillages.length === 0) {
        console.warn("No villages found for this commune. Checking data structure:");
        console.log("Available village IDs:", villageEntries.map(([id]) => id).slice(0, 10));
        console.log("Looking for villages starting with:", communeCode);
    }

    filteredVillages.forEach(([id, village]) => {
        const villageName = village.name.km + " (" + village.name.latin + ")";
        const option = new Option(villageName, id);
        villageSelect.add(option);
    });
}

// 7. Initialize Current Address Logic
async function initCurrentAddressLogic() {
    console.log("Initializing current address logic...");

    const provinceSelect = document.getElementById('province');
    const districtSelect = document.getElementById('district');
    const communeSelect = document.getElementById('commune');
    const villageSelect = document.getElementById('village');

    // Reset all dropdowns first
    provinceSelect.innerHTML = '<option selected disabled value="">Select Province...</option>';
    resetDependentDropdowns(districtSelect, communeSelect, villageSelect);

    try {
        // Load Provinces
        console.log("Loading provinces...");
        if (!addressData.provinces) {
            addressData.provinces = await fetchYaml('provinces.yml');
        }

        if (!addressData.provinces || !addressData.provinces.provinces) {
            throw new Error("Provinces data is empty or invalid");
        }

        populateProvinceDropdown(provinceSelect, addressData.provinces);
        console.log("Current address provinces loaded successfully");

    } catch (error) {
        console.error("Error initializing current address logic:", error);
        provinceSelect.innerHTML = '<option selected disabled value="">Error loading provinces</option>';
    }

    // Province change event
    provinceSelect.addEventListener('change', async function () {
        const provinceId = this.value;
        console.log(`Current address - Selected province ID: ${provinceId}`);
        await populateDistricts(provinceId, 'district', 'commune', 'village');
    });

    // District change event
    districtSelect.addEventListener('change', async function () {
        const districtId = this.value;
        console.log(`Current address - Selected district ID: ${districtId}`);
        await populateCommunes(districtId, 'commune', 'village');
    });

    // Commune change event
    communeSelect.addEventListener('change', async function () {
        const communeId = this.value;
        console.log(`Current address - Selected commune ID: ${communeId}`);
        await populateVillages(communeId, 'village');
    });
}

// 8. Initialize Permanent Address Logic
async function initPermanentAddressLogic() {
    console.log("Initializing permanent address logic...");

    const provinceSelect = document.getElementById('permanent-province');
    const districtSelect = document.getElementById('permanent-district');
    const communeSelect = document.getElementById('permanent-commune');
    const villageSelect = document.getElementById('permanent-village');

    // Reset all dropdowns first
    provinceSelect.innerHTML = '<option selected disabled value="">Select Province...</option>';
    resetDependentDropdowns(districtSelect, communeSelect, villageSelect);

    try {
        // Load Provinces if not already loaded
        console.log("Loading provinces for permanent address...");
        if (!addressData.provinces) {
            addressData.provinces = await fetchYaml('provinces.yml');
        }

        if (!addressData.provinces || !addressData.provinces.provinces) {
            throw new Error("Provinces data is empty or invalid");
        }

        populateProvinceDropdown(provinceSelect, addressData.provinces);
        console.log("Permanent address provinces loaded successfully");

    } catch (error) {
        console.error("Error initializing permanent address logic:", error);
        provinceSelect.innerHTML = '<option selected disabled value="">Error loading provinces</option>';
    }

    // Province change event
    provinceSelect.addEventListener('change', async function () {
        const provinceId = this.value;
        console.log(`Permanent address - Selected province ID: ${provinceId}`);
        await populateDistricts(provinceId, 'permanent-district', 'permanent-commune', 'permanent-village');
    });

    // District change event
    districtSelect.addEventListener('change', async function () {
        const districtId = this.value;
        console.log(`Permanent address - Selected district ID: ${districtId}`);
        await populateCommunes(districtId, 'permanent-commune', 'permanent-village');
    });

    // Commune change event
    communeSelect.addEventListener('change', async function () {
        const communeId = this.value;
        console.log(`Permanent address - Selected commune ID: ${communeId}`);
        await populateVillages(communeId, 'permanent-village');
    });
}

// 9. Main initialization function
async function initAllAddressSections() {
    console.log("Initializing all address sections...");
    
    // Initialize both address sections
    await initCurrentAddressLogic();
    await initPermanentAddressLogic();
    
    console.log("All address sections initialized successfully!");
}


// 11. Debug function to check data structure
async function debugDataStructure() {
    console.log("=== Debug: Checking Data Structure ===");

    // Check provinces
    if (addressData.provinces) {
        console.log("Provinces data loaded");
        const provinceEntries = Object.entries(addressData.provinces.provinces || {});
        console.log(`Found ${provinceEntries.length} provinces`);
        provinceEntries.slice(0, 3).forEach(([id, details]) => {
            console.log(`Province ID: ${id}, Name: ${details.name.km} (${details.name.latin})`);
        });
    }

    // Check districts
    if (addressData.districts) {
        console.log("Districts data loaded");
        const districtEntries = Object.entries(addressData.districts.districts || {});
        console.log(`Found ${districtEntries.length} districts`);
        districtEntries.slice(0, 5).forEach(([id, details]) => {
            console.log(`District ID: ${id}, Name: ${details.name.km}, Province Code: ${id.slice(0, 2)}`);
        });
    }

    // Check communes
    if (addressData.communes) {
        console.log("Communes data loaded");
        const communeEntries = Object.entries(addressData.communes.communes || {});
        console.log(`Found ${communeEntries.length} communes`);
        communeEntries.slice(0, 5).forEach(([id, commune]) => {
            console.log(`Commune ID: ${id}, Name: ${commune.name.km}`);
            console.log(`  District Code (first 4 digits): ${id.slice(0, 4)}`);
        });
    }

    // Check villages
    if (addressData.villages) {
        console.log("Villages data loaded");
        const villageEntries = Object.entries(addressData.villages.villages || {});
        console.log(`Found ${villageEntries.length} villages`);
        villageEntries.slice(0, 5).forEach(([id, village]) => {
            console.log(`Village ID: ${id}, Name: ${village.name.km}`);
            console.log(`  Commune Code (first 6 digits): ${id.slice(0, 6)}`);
        });
    }
}

// 12. Initialize everything when DOM is loaded
document.addEventListener('DOMContentLoaded', async function() {
    console.log("DOM loaded, initializing address sections...");
    
    // Initialize all address sections
    await initAllAddressSections();
    
    console.log("Address system ready!");
});

// 13. Test function for debugging
async function testWithExampleData() {
    console.log("=== Testing with example data ===");

    // Load all data
    addressData.provinces = await fetchYaml('provinces.yml');
    addressData.districts = await fetchYaml('districts.yml');
    addressData.communes = await fetchYaml('communes.yml');
    addressData.villages = await fetchYaml('villages.yml');

    await debugDataStructure();

    // Test case for current address: Banteay Meanchey (01) -> Ou Chrov district (0101)
    const currentProvinceSelect = document.getElementById('province');

    // Find Banteay Meanchey province (assuming ID is '01')
    for (let option of currentProvinceSelect.options) {
        if (option.text.includes("Banteay Meanchey") || option.text.includes("បន្ទាយមានជ័យ")) {
            currentProvinceSelect.value = option.value;
            break;
        }
    }

    if (currentProvinceSelect.value) {
        console.log(`Current address - Selected province: ${currentProvinceSelect.value}`);
        await populateDistricts(currentProvinceSelect.value, 'district', 'commune', 'village');

        // Wait a bit then select Ou Chrov district
        setTimeout(async () => {
            const currentDistrictSelect = document.getElementById('district');
            for (let option of currentDistrictSelect.options) {
                if (option.text.includes("Ou Chrov") || option.text.includes("អូរជ្រៅ")) {
                    currentDistrictSelect.value = option.value;
                    break;
                }
            }

            if (currentDistrictSelect.value) {
                console.log(`Current address - Selected district: ${currentDistrictSelect.value}`);
                await populateCommunes(currentDistrictSelect.value, 'commune', 'village');

                // Wait a bit then select a commune
                setTimeout(async () => {
                    const currentCommuneSelect = document.getElementById('commune');
                    if (currentCommuneSelect.options.length > 1) {
                        currentCommuneSelect.value = currentCommuneSelect.options[1].value;
                        console.log(`Current address - Selected commune: ${currentCommuneSelect.value}`);
                        await populateVillages(currentCommuneSelect.value, 'village');
                    }
                }, 500);
            }
        }, 500);
    }
}