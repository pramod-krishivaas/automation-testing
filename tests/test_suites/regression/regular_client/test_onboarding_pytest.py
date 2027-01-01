import time
import allure
import pytest
import json
import os

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy

from utils.location_utils import reset_device_location

from tests.pages.regular_client.regular_client_onboarding_page import (
    inter_crop_name_dropdown, inter_crop_name_item, inter_crop_name_search_input,
    inter_crop_short_duration_button, inter_crop_sowing_date_input, load_locators_once,
    add_button, add_farmer_button, crop_name_dropdown, perennial_crop_name_item,
    plantation_date, crop_name_search_input, seasonal_crop_name_item,
    short_duration_button, transplanted_btn, transplanted_date_inp, skip_crop,
    calendar_ok_button, submit_crop_button, add_farmer_name_input,
    add_farmer_phone_input, submit_button_add_farmer, back_arrow_icon,
    submit_button_add_farm, field_agent_dropdown, field_agent_dropdown_item,
    draw_boundary_buton_on_modal, draw_boundary_on_map, save_boundary_button,
    set_run_location, search_input, search_result, save_approve_boundary,
    sowing_date_input, cancel_button, three_dots_menu, add_crop,
    add_boundary_from_three_dots,
)

from tests.pages.regular_client.regular_field_updates_page import (farmer, farmer_list_tab)


@allure.epic("Onboarding Flow")
@allure.feature("Authentication")
class TestOnboarding:

    @pytest.fixture(scope="class", autouse=True)
    def setup(self, request):
        load_locators_once(self, request)

    @allure.story('Farmer List - Active( Tab)')
    @allure.title('ONBOARDPOS_TC_001 -- List - Active Tab Verify that the Active tab displays the current farmer list with the applicable filters in the Regular Client App.')
    def test_ONBOARDPOS_TC_001(self, driver):
        """Test Type: Positive
        Preconditions: Farmer module open
        Test Data: Role: Administrator
        Expected Result: Active tab shows current farmers; filter bar shows Business Unit, Location, Role Level and Crop (no Year/Season); Total Records counter shown (e.g., 10/314)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the Regular Client App'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_001 step 1
                test_flow_steps.append({"step": '1. Open the Regular Client App', "status": "Planned"})
            with allure.step('2. Verify that the Dashboard tab is displayed.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_001 step 2
                test_flow_steps.append({"step": '2. Verify that the Dashboard tab is displayed.', "status": "Planned"})
            with allure.step('3. Tap Farmer in the bottom navigation bar.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_001 step 3
                test_flow_steps.append({"step": '3. Tap Farmer in the bottom navigation bar.', "status": "Planned"})
            with allure.step('4. Verify that the Active, Pending, and Historical tabs are displayed.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_001 step 4
                test_flow_steps.append({"step": '4. Verify that the Active, Pending, and Historical tabs are displayed.', "status": "Planned"})
            with allure.step('5. Select the Active tab.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_001 step 5
                test_flow_steps.append({"step": '5. Select the Active tab.', "status": "Planned"})
            with allure.step('6. Verify the available filters.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_001 step 6
                test_flow_steps.append({"step": '6. Verify the available filters.', "status": "Planned"})
            with allure.step('7. Verify the farmer list and Total Records counter.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_001 step 7
                test_flow_steps.append({"step": '7. Verify the farmer list and Total Records counter.', "status": "Planned"})
            with allure.step('Verify expected result: Active tab shows current farmers; filter bar shows Business Unit, Location, Role Level and Crop (no Year/Season); Total Records counter shown (e.g., 10/314).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_001
                test_flow_steps.append({"step": 'Verify: Active tab shows current farmers; filter bar shows Business Unit, Location, Role Level and Crop (no Year/Season); Total Records counter shown (e.g., 10/314).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_001_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_002 -- Apply Business Unit filter on Active list')
    def test_ONBOARDPOS_TC_002(self, driver):
        """Test Type: Positive
        Preconditions: Active tab open
        Test Data: Business Unit = TestTeam (220)( example )
        Expected Result: Active list is filtered to the selected Business Unit; count updates."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Business Unit filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_002 step 1
                test_flow_steps.append({"step": '1. Tap Business Unit filter', "status": "Planned"})
            with allure.step('2. Select TestTeam (220)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_002 step 2
                test_flow_steps.append({"step": '2. Select TestTeam (220)', "status": "Planned"})
            with allure.step('3. Apply'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_002 step 3
                test_flow_steps.append({"step": '3. Apply', "status": "Planned"})
            with allure.step('Verify expected result: Active list is filtered to the selected Business Unit; count updates.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_002
                test_flow_steps.append({"step": 'Verify: Active list is filtered to the selected Business Unit; count updates.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_002_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_003 -- Apply Location filter on Active list')
    def test_ONBOARDPOS_TC_003(self, driver):
        """Test Type: Positive
        Preconditions: Active tab open
        Test Data: Village = Ankampalem ( example )
        Expected Result: Active list shows farmers from the selected village only."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Location filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_003 step 1
                test_flow_steps.append({"step": '1. Tap Location filter', "status": "Planned"})
            with allure.step('2. Select State/District/Mandal/Village = Ankampalem'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_003 step 2
                test_flow_steps.append({"step": '2. Select State/District/Mandal/Village = Ankampalem', "status": "Planned"})
            with allure.step('3. Tap Search'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_003 step 3
                test_flow_steps.append({"step": '3. Tap Search', "status": "Planned"})
            with allure.step('Verify expected result: Active list shows farmers from the selected village only.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_003
                test_flow_steps.append({"step": 'Verify: Active list shows farmers from the selected village only.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_003_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_004 -- Apply Role Level filter on Active list')
    def test_ONBOARDPOS_TC_004(self, driver):
        """Test Type: Positive
        Preconditions: Active tab open
        Test Data: Role Level = Sagar Rayaprolu(example)
        Expected Result: Active list shows farmers mapped to the selected field agent."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Role Level filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_004 step 1
                test_flow_steps.append({"step": '1. Tap Role Level filter', "status": "Planned"})
            with allure.step('2. Select field agent Sagar Rayaprolu'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_004 step 2
                test_flow_steps.append({"step": '2. Select field agent Sagar Rayaprolu', "status": "Planned"})
            with allure.step('3. Apply'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_004 step 3
                test_flow_steps.append({"step": '3. Apply', "status": "Planned"})
            with allure.step('Verify expected result: Active list shows farmers mapped to the selected field agent.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_004
                test_flow_steps.append({"step": 'Verify: Active list shows farmers mapped to the selected field agent.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_004_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_005 -- Apply Crop filter on Active list')
    def test_ONBOARDPOS_TC_005(self, driver):
        """Test Type: Positive
        Preconditions: Active tab open
        Test Data: Crop = Banana( example )
        Expected Result: Active list shows only farmers with Banana crop."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Crop filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_005 step 1
                test_flow_steps.append({"step": '1. Tap Crop filter', "status": "Planned"})
            with allure.step('2. Search/select Banana'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_005 step 2
                test_flow_steps.append({"step": '2. Search/select Banana', "status": "Planned"})
            with allure.step('3. Apply'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_005 step 3
                test_flow_steps.append({"step": '3. Apply', "status": "Planned"})
            with allure.step('Verify expected result: Active list shows only farmers with Banana crop.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_005
                test_flow_steps.append({"step": 'Verify: Active list shows only farmers with Banana crop.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_005_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_006 -- Changing Business Unit refreshes Location, Role, Crop')
    def test_ONBOARDPOS_TC_006(self, driver):
        """Test Type: Positive
        Preconditions: Active tab: Select the BU and apply the available filters.
        Test Data: BU changed TestTeam -> bu1 (315)( example )
        Expected Result: Location, Role and Crop reset and reload for the new Business Unit."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Set Location/Role/Crop after selecting a BU'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_006 step 1
                test_flow_steps.append({"step": '1. Set Location/Role/Crop after selecting a BU', "status": "Planned"})
            with allure.step('2. Change Business Unit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_006 step 2
                test_flow_steps.append({"step": '2. Change Business Unit', "status": "Planned"})
            with allure.step('3. Observe Location, Role, Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_006 step 3
                test_flow_steps.append({"step": '3. Observe Location, Role, Crop', "status": "Planned"})
            with allure.step('Verify expected result: Location, Role and Crop reset and reload for the new Business Unit.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_006
                test_flow_steps.append({"step": 'Verify: Location, Role and Crop reset and reload for the new Business Unit.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_006_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_007 -- Changing Location refreshes Role and Crop')
    def test_ONBOARDPOS_TC_007(self, driver):
        """Test Type: Positive
        Preconditions: Active tab; Location with Role/Crop set
        Test Data: Location changed Jaggaram -> Katkuru( example )
        Expected Result: Role and Crop reset and reload for the new Location."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Set Role and Crop after selecting a Location'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_007 step 1
                test_flow_steps.append({"step": '1. Set Role and Crop after selecting a Location', "status": "Planned"})
            with allure.step('2. Change Location'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_007 step 2
                test_flow_steps.append({"step": '2. Change Location', "status": "Planned"})
            with allure.step('3. Observe Role and Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_007 step 3
                test_flow_steps.append({"step": '3. Observe Role and Crop', "status": "Planned"})
            with allure.step('Verify expected result: Role and Crop reset and reload for the new Location.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_007
                test_flow_steps.append({"step": 'Verify: Role and Crop reset and reload for the new Location.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_007_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_008 -- Changing Role refreshes Crop')
    def test_ONBOARDPOS_TC_008(self, driver):
        """Test Type: Positive
        Preconditions: Active tab; Role and Crop set
        Test Data: Role changed ram user -> vikas( example )
        Expected Result: Crop filter resets and reloads for the new Role."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Set Crop after selecting Role'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_008 step 1
                test_flow_steps.append({"step": '1. Set Crop after selecting Role', "status": "Planned"})
            with allure.step('2. Change Role'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_008 step 2
                test_flow_steps.append({"step": '2. Change Role', "status": "Planned"})
            with allure.step('3. Observe Crop filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_008 step 3
                test_flow_steps.append({"step": '3. Observe Crop filter', "status": "Planned"})
            with allure.step('Verify expected result: Crop filter resets and reloads for the new Role.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_008
                test_flow_steps.append({"step": 'Verify: Crop filter resets and reloads for the new Role.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_008_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_009 -- Search active farmer by name/crop/location')
    def test_ONBOARDPOS_TC_009(self, driver):
        """Test Type: Positive
        Preconditions: Active tab open
        Test Data: Search = "Vineeth"( example )
        Expected Result: Matching active farmers appear instantly; count updates."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Type "Vineeth" in search box'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_009 step 1
                test_flow_steps.append({"step": '1. Type "Vineeth" in search box', "status": "Planned"})
            with allure.step('2. Observe results'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_009 step 2
                test_flow_steps.append({"step": '2. Observe results', "status": "Planned"})
            with allure.step('Verify expected result: Matching active farmers appear instantly; count updates.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_009
                test_flow_steps.append({"step": 'Verify: Matching active farmers appear instantly; count updates.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_009_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_010 -- Reset filters restores full active list')
    def test_ONBOARDPOS_TC_010(self, driver):
        """Test Type: Positive
        Preconditions: Active tab with filters applied
        Test Data: Filters applied then cleared
        Expected Result: Filters reset to All and the full active list with original count is restored."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply BU/Location/Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_010 step 1
                test_flow_steps.append({"step": '1. Apply BU/Location/Crop', "status": "Planned"})
            with allure.step('2. Clear all filters'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_010 step 2
                test_flow_steps.append({"step": '2. Clear all filters', "status": "Planned"})
            with allure.step('3. Observe list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_010 step 3
                test_flow_steps.append({"step": '3. Observe list', "status": "Planned"})
            with allure.step('Verify expected result: Filters reset to All and the full active list with original count is restored.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_010
                test_flow_steps.append({"step": 'Verify: Filters reset to All and the full active list with original count is restored.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_010_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_011 -- Screen load performance of Active list')
    def test_ONBOARDPOS_TC_011(self, driver):
        """Test Type: Positive
        Preconditions: Stable network; Active tab
        Test Data: ~314 total records( example )
        Expected Result: The first page of the Active farmer list should load within 3 seconds without freezing or slowing down the app."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the Farmer module.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_011 step 1
                test_flow_steps.append({"step": '1. Open the Farmer module.', "status": "Planned"})
            with allure.step('2. Open the Active tab.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_011 step 2
                test_flow_steps.append({"step": '2. Open the Active tab.', "status": "Planned"})
            with allure.step('3. Measure the time taken for the first page of farmer records to appear.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_011 step 3
                test_flow_steps.append({"step": '3. Measure the time taken for the first page of farmer records to appear.', "status": "Planned"})
            with allure.step('Verify expected result: The first page of the Active farmer list should load within 3 seconds without freezing or slowing down the app.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_011
                test_flow_steps.append({"step": 'Verify: The first page of the Active farmer list should load within 3 seconds without freezing or slowing down the app.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_011_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_012 -- Filter response time is acceptable')
    def test_ONBOARDPOS_TC_012(self, driver):
        """Test Type: Positive
        Preconditions: Active tab
        Test Data: Any single filter
        Expected Result: Filtered results render within an acceptable time (e.g., <= 2 seconds)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply a filter and start timing'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_012 step 1
                test_flow_steps.append({"step": '1. Apply a filter and start timing', "status": "Planned"})
            with allure.step('2. Note time until filtered list renders'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_012 step 2
                test_flow_steps.append({"step": '2. Note time until filtered list renders', "status": "Planned"})
            with allure.step('Verify expected result: Filtered results render within an acceptable time (e.g., <= 2 seconds).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_012
                test_flow_steps.append({"step": 'Verify: Filtered results render within an acceptable time (e.g., <= 2 seconds).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_012_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_013 -- Empty active list shows No data found')
    def test_ONBOARDPOS_TC_013(self, driver):
        """Test Type: Negative
        Preconditions: Active tab open
        Test Data: BU/Location combo with no active farmers
        Expected Result: The message "No data found" should be displayed, the record count should be 0, and the Add (+) button should remain available."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply filters for a BU/Location with no active farmers.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_013 step 1
                test_flow_steps.append({"step": '1. Apply filters for a BU/Location with no active farmers.', "status": "Planned"})
            with allure.step('2. Observe the farmer list.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_013 step 2
                test_flow_steps.append({"step": '2. Observe the farmer list.', "status": "Planned"})
            with allure.step('Verify expected result: The message "No data found" should be displayed, the record count should be 0, and the Add (+) button should remain available.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_013
                test_flow_steps.append({"step": 'Verify: The message "No data found" should be displayed, the record count should be 0, and the Add (+) button should remain available.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_013_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_014 -- Verify search handles special characters safely')
    def test_ONBOARDPOS_TC_014(self, driver):
        """Test Type: Negative
        Preconditions: Active tab open
        Test Data: Search = "'; DROP TABLE--"
        Expected Result: The input should be treated as plain text. The app should display matching results or a "No data found" message without crashing, executing unwanted commands, or showing a server error."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Enter the special characters in the search box.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_014 step 1
                test_flow_steps.append({"step": '1. Enter the special characters in the search box.', "status": "Planned"})
            with allure.step('2. Observe the search results and app behaviour.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_014 step 2
                test_flow_steps.append({"step": '2. Observe the search results and app behaviour.', "status": "Planned"})
            with allure.step('Verify expected result: The input should be treated as plain text. The app should display matching results or a "No data found" message without crashing, executing unwanted commands, or showing a server error.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_014
                test_flow_steps.append({"step": 'Verify: The input should be treated as plain text. The app should display matching results or a "No data found" message without crashing, executing unwanted commands, or showing a server error.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_014_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_015 -- Open Pending tab and view pending farmer list')
    def test_ONBOARDPOS_TC_015(self, driver):
        """Test Type: Positive
        Preconditions: Farmer module open
        Test Data: Role: Administrator
        Expected Result: The Pending tab should display pending farmers. The Business Unit and Role filters should be visible, along with the total records count (e.g., 10/60)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Farmer in bottom nav'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_015 step 1
                test_flow_steps.append({"step": '1. Tap Farmer in bottom nav', "status": "Planned"})
            with allure.step('2. Tap "Pending" tab'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_015 step 2
                test_flow_steps.append({"step": '2. Tap "Pending" tab', "status": "Planned"})
            with allure.step('3. Observe list and filters'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_015 step 3
                test_flow_steps.append({"step": '3. Observe list and filters', "status": "Planned"})
            with allure.step('Verify expected result: The Pending tab should display pending farmers. The Business Unit and Role filters should be visible, along with the total records count (e.g., 10/60).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_015
                test_flow_steps.append({"step": 'Verify: The Pending tab should display pending farmers. The Business Unit and Role filters should be visible, along with the total records count (e.g., 10/60).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_015_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_016 -- Apply Business Unit filter on Pending list')
    def test_ONBOARDPOS_TC_016(self, driver):
        """Test Type: Positive
        Preconditions: Pending tab open
        Test Data: Business Unit = TestTeam (220)( example )
        Expected Result: Pending list is filtered to the selected Business Unit; count updates."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Business Unit filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_016 step 1
                test_flow_steps.append({"step": '1. Tap Business Unit filter', "status": "Planned"})
            with allure.step('2. Select TestTeam (220)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_016 step 2
                test_flow_steps.append({"step": '2. Select TestTeam (220)', "status": "Planned"})
            with allure.step('3. Apply'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_016 step 3
                test_flow_steps.append({"step": '3. Apply', "status": "Planned"})
            with allure.step('Verify expected result: Pending list is filtered to the selected Business Unit; count updates.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_016
                test_flow_steps.append({"step": 'Verify: Pending list is filtered to the selected Business Unit; count updates.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_016_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_017 -- Apply Role filter on Pending list')
    def test_ONBOARDPOS_TC_017(self, driver):
        """Test Type: Positive
        Preconditions: Pending tab open
        Test Data: Role = ram user( example )
        Expected Result: Pending list is filtered to the selected role."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Role filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_017 step 1
                test_flow_steps.append({"step": '1. Tap Role filter', "status": "Planned"})
            with allure.step('2. Select ram user'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_017 step 2
                test_flow_steps.append({"step": '2. Select ram user', "status": "Planned"})
            with allure.step('3. Apply'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_017 step 3
                test_flow_steps.append({"step": '3. Apply', "status": "Planned"})
            with allure.step('Verify expected result: Pending list is filtered to the selected role.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_017
                test_flow_steps.append({"step": 'Verify: Pending list is filtered to the selected role.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_017_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_018 -- Changing Business Unit refreshes Role filter')
    def test_ONBOARDPOS_TC_018(self, driver):
        """Test Type: Positive
        Preconditions: Pending tab; BU and Role set
        Test Data: BU changed TestTeam -> Test Prathamesh OPT (347)( example )
        Expected Result: On Business Unit change, the Role filter resets and reloads roles belonging to the new Business Unit."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select a Business Unit and a Role'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_018 step 1
                test_flow_steps.append({"step": '1. Select a Business Unit and a Role', "status": "Planned"})
            with allure.step('2. Change the Business Unit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_018 step 2
                test_flow_steps.append({"step": '2. Change the Business Unit', "status": "Planned"})
            with allure.step('3. Observe the Role filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_018 step 3
                test_flow_steps.append({"step": '3. Observe the Role filter', "status": "Planned"})
            with allure.step('Verify expected result: On Business Unit change, the Role filter resets and reloads roles belonging to the new Business Unit.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_018
                test_flow_steps.append({"step": 'Verify: On Business Unit change, the Role filter resets and reloads roles belonging to the new Business Unit.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_018_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_019 -- Search pending farmer')
    def test_ONBOARDPOS_TC_019(self, driver):
        """Test Type: Positive
        Preconditions: Pending tab open
        Test Data: Search = "Qr farmer"( example )
        Expected Result: Matching pending farmers are listed."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Type "Qr farmer" in the search box'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_019 step 1
                test_flow_steps.append({"step": '1. Type "Qr farmer" in the search box', "status": "Planned"})
            with allure.step('2. Observe results'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_019 step 2
                test_flow_steps.append({"step": '2. Observe results', "status": "Planned"})
            with allure.step('Verify expected result: Matching pending farmers are listed.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_019
                test_flow_steps.append({"step": 'Verify: Matching pending farmers are listed.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_019_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_020 -- Refresh pending list')
    def test_ONBOARDPOS_TC_020(self, driver):
        """Test Type: Positive
        Preconditions: Pending tab open
        Test Data: -
        Expected Result: List reloads with latest pending farmers from server."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Pull to refresh the list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_020 step 1
                test_flow_steps.append({"step": '1. Pull to refresh the list', "status": "Planned"})
            with allure.step('Verify expected result: List reloads with latest pending farmers from server.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_020
                test_flow_steps.append({"step": 'Verify: List reloads with latest pending farmers from server.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_020_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_021 -- Pagination on pending list')
    def test_ONBOARDPOS_TC_021(self, driver):
        """Test Type: Positive
        Preconditions: Pending tab with >1 page
        Test Data: Total 10/60( example )
        Expected Result: Next page of pending farmers appends without duplicates; count increases."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Scroll to bottom'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_021 step 1
                test_flow_steps.append({"step": '1. Scroll to bottom', "status": "Planned"})
            with allure.step('2. Observe next page load'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_021 step 2
                test_flow_steps.append({"step": '2. Observe next page load', "status": "Planned"})
            with allure.step('Verify expected result: Next page of pending farmers appends without duplicates; count increases.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_021
                test_flow_steps.append({"step": 'Verify: Next page of pending farmers appends without duplicates; count increases.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_021_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_022 -- Empty pending list state')
    def test_ONBOARDPOS_TC_022(self, driver):
        """Test Type: Negative
        Preconditions: Pending tab open
        Test Data: BU with no pending farmers
        Expected Result: "No data found." empty state is shown with count 0."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply a Business Unit with no pending farmers'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_022 step 1
                test_flow_steps.append({"step": '1. Apply a Business Unit with no pending farmers', "status": "Planned"})
            with allure.step('2. Observe list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_022 step 2
                test_flow_steps.append({"step": '2. Observe list', "status": "Planned"})
            with allure.step('Verify expected result: "No data found." empty state is shown with count 0.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_022
                test_flow_steps.append({"step": 'Verify: "No data found." empty state is shown with count 0.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_022_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_023 -- Open Historical tab and view filter bar')
    def test_ONBOARDPOS_TC_023(self, driver):
        """Test Type: Positive
        Preconditions: User is logged in; Farmer module open
        Test Data: Role: Administrator; Records available in past seasons
        Expected Result: Historical tab is selected (highlighted); filter bar shows Year, Season, Business Unit, Location, Role Level and Crop filters; Total Records counter is displayed (e.g., 5/5)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Farmer in bottom navigation'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_023 step 1
                test_flow_steps.append({"step": '1. Tap Farmer in bottom navigation', "status": "Planned"})
            with allure.step('2. Tap the "Historical" tab'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_023 step 2
                test_flow_steps.append({"step": '2. Tap the "Historical" tab', "status": "Planned"})
            with allure.step('3. Observe the filter bar at the top'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_023 step 3
                test_flow_steps.append({"step": '3. Observe the filter bar at the top', "status": "Planned"})
            with allure.step('Verify expected result: Historical tab is selected (highlighted); filter bar shows Year, Season, Business Unit, Location, Role Level and Crop filters; Total Records counter is displayed (e.g., 5/5).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_023
                test_flow_steps.append({"step": 'Verify: Historical tab is selected (highlighted); filter bar shows Year, Season, Business Unit, Location, Role Level and Crop filters; Total Records counter is displayed (e.g., 5/5).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_023_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_024 -- Apply Year filter and view filtered historical list')
    def test_ONBOARDPOS_TC_024(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open with data across 2023/2024/2025
        Test Data: Year = 2024
        Expected Result: Only farmers with historical records in 2024 are listed; Total Records count updates to reflect the 2024 subset."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap the Year filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_024 step 1
                test_flow_steps.append({"step": '1. Tap the Year filter', "status": "Planned"})
            with allure.step('2. Select "2024" from the list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_024 step 2
                test_flow_steps.append({"step": '2. Select "2024" from the list', "status": "Planned"})
            with allure.step('3. Observe the historical farmer list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_024 step 3
                test_flow_steps.append({"step": '3. Observe the historical farmer list', "status": "Planned"})
            with allure.step('Verify expected result: Only farmers with historical records in 2024 are listed; Total Records count updates to reflect the 2024 subset.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_024
                test_flow_steps.append({"step": 'Verify: Only farmers with historical records in 2024 are listed; Total Records count updates to reflect the 2024 subset.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_024_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_025 -- Apply Season filter (Rabi/Winter) on historical list')
    def test_ONBOARDPOS_TC_025(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open; Year selected
        Test Data: Season = Seasonal - Rabi/Winter season
        Expected Result: List is filtered to farmers with Rabi/Winter season historical records; count updates accordingly."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap the Season filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_025 step 1
                test_flow_steps.append({"step": '1. Tap the Season filter', "status": "Planned"})
            with allure.step('2. Select "Seasonal - Rabi/Winter season"'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_025 step 2
                test_flow_steps.append({"step": '2. Select "Seasonal - Rabi/Winter season"', "status": "Planned"})
            with allure.step('3. Observe the list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_025 step 3
                test_flow_steps.append({"step": '3. Observe the list', "status": "Planned"})
            with allure.step('Verify expected result: List is filtered to farmers with Rabi/Winter season historical records; count updates accordingly.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_025
                test_flow_steps.append({"step": 'Verify: List is filtered to farmers with Rabi/Winter season historical records; count updates accordingly.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_025_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_026 -- Verify filtering by Business Unit')
    def test_ONBOARDPOS_TC_026(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open
        Test Data: Business Unit = TestTeam (220) > bu1 (315)( example )
        Expected Result: Only historical farmers belonging to bu1 (315) should be displayed, and the record count should update accordingly"""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('. Tap the Business Unit filter.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_026 step 1
                test_flow_steps.append({"step": '. Tap the Business Unit filter.', "status": "Planned"})
            with allure.step('2. Expand TestTeam (220).'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_026 step 2
                test_flow_steps.append({"step": '2. Expand TestTeam (220).', "status": "Planned"})
            with allure.step('3. Select bu1 (315).'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_026 step 3
                test_flow_steps.append({"step": '3. Select bu1 (315).', "status": "Planned"})
            with allure.step('4. Tap Apply.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_026 step 4
                test_flow_steps.append({"step": '4. Tap Apply.', "status": "Planned"})
            with allure.step('Verify expected result: Only historical farmers belonging to bu1 (315) should be displayed, and the record count should update accordingly'):
                # TODO: Implement assertion for ONBOARDPOS_TC_026
                test_flow_steps.append({"step": 'Verify: Only historical farmers belonging to bu1 (315) should be displayed, and the record count should update accordingly', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_026_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_027 -- Verify filtering by location')
    def test_ONBOARDPOS_TC_027(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open
        Test Data: State=Telangana, District=Bhadradri Kothagudem, Mandal=Dammapeta, Village=Jaggaram( example )
        Expected Result: List is filtered to farmers in Jaggaram village; results match the selected location hierarchy."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Location filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_027 step 1
                test_flow_steps.append({"step": '1. Tap Location filter', "status": "Planned"})
            with allure.step('2. Select State = Telangana'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_027 step 2
                test_flow_steps.append({"step": '2. Select State = Telangana', "status": "Planned"})
            with allure.step('3. Select District = Bhadradri Kothagudem'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_027 step 3
                test_flow_steps.append({"step": '3. Select District = Bhadradri Kothagudem', "status": "Planned"})
            with allure.step('4. Select Mandal = Dammapeta'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_027 step 4
                test_flow_steps.append({"step": '4. Select Mandal = Dammapeta', "status": "Planned"})
            with allure.step('5. Select Village = Jaggaram'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_027 step 5
                test_flow_steps.append({"step": '5. Select Village = Jaggaram', "status": "Planned"})
            with allure.step('6. Tap Search'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_027 step 6
                test_flow_steps.append({"step": '6. Tap Search', "status": "Planned"})
            with allure.step('Verify expected result: List is filtered to farmers in Jaggaram village; results match the selected location hierarchy.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_027
                test_flow_steps.append({"step": 'Verify: List is filtered to farmers in Jaggaram village; results match the selected location hierarchy.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_027_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_028 -- Apply Role Level filter')
    def test_ONBOARDPOS_TC_028(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open
        Test Data: Role Level = ram user( example )
        Expected Result: List shows only historical farmers assigned to the selected role/field agent."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Role Level filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_028 step 1
                test_flow_steps.append({"step": '1. Tap Role Level filter', "status": "Planned"})
            with allure.step('2. Search or Expand the org tree'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_028 step 2
                test_flow_steps.append({"step": '2. Search or Expand the org tree', "status": "Planned"})
            with allure.step('3. Select field agent "ram user"'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_028 step 3
                test_flow_steps.append({"step": '3. Select field agent "ram user"', "status": "Planned"})
            with allure.step('4. Apply'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_028 step 4
                test_flow_steps.append({"step": '4. Apply', "status": "Planned"})
            with allure.step('Verify expected result: List shows only historical farmers assigned to the selected role/field agent.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_028
                test_flow_steps.append({"step": 'Verify: List shows only historical farmers assigned to the selected role/field agent.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_028_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_029 -- Apply Crop filter (Paddy)')
    def test_ONBOARDPOS_TC_029(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open
        Test Data: Crop = Paddy( example )
        Expected Result: List shows only historical farmers whose crop is Paddy."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Crop filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_029 step 1
                test_flow_steps.append({"step": '1. Tap Crop filter', "status": "Planned"})
            with allure.step('2. Search/Select "Paddy"'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_029 step 2
                test_flow_steps.append({"step": '2. Search/Select "Paddy"', "status": "Planned"})
            with allure.step('3. Apply'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_029 step 3
                test_flow_steps.append({"step": '3. Apply', "status": "Planned"})
            with allure.step('Verify expected result: List shows only historical farmers whose crop is Paddy.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_029
                test_flow_steps.append({"step": 'Verify: List shows only historical farmers whose crop is Paddy.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_029_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_030 -- Changing Year refreshes Season, Business Unit, Location, Role, Crop')
    def test_ONBOARDPOS_TC_030(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open with Season/BU/Location/Role/Crop already selected
        Test Data: Year changed 2025 -> 2023
        Expected Result: When the Year changes, the Season, Business Unit, Location, Role Level, and Crop filters should reset to All/default. Their options should reload based on the selected year, 2023."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select Year = 2025.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_030 step 1
                test_flow_steps.append({"step": '1. Select Year = 2025.', "status": "Planned"})
            with allure.step('2. Change the Year to 2023.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_030 step 2
                test_flow_steps.append({"step": '2. Change the Year to 2023.', "status": "Planned"})
            with allure.step('3. Check all dependent filters.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_030 step 3
                test_flow_steps.append({"step": '3. Check all dependent filters.', "status": "Planned"})
            with allure.step('Verify expected result: When the Year changes, the Season, Business Unit, Location, Role Level, and Crop filters should reset to All/default. Their options should reload based on the selected year, 2023.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_030
                test_flow_steps.append({"step": 'Verify: When the Year changes, the Season, Business Unit, Location, Role Level, and Crop filters should reset to All/default. Their options should reload based on the selected year, 2023.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_030_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_031 -- Changing Season refreshes Business Unit, Location, Role, Crop')
    def test_ONBOARDPOS_TC_031(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab is open, and Year, Season, Business Unit, Location, Role Level, and Crop filters are selected.
        Test Data: Season changed Kharif -> Rabi
        Expected Result: The Business Unit, Location, Role Level, and Crop filters should reset to All/default and reload options for the selected Season. The Year should remain unchanged."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select a Year and Season.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_031 step 1
                test_flow_steps.append({"step": '1. Select a Year and Season.', "status": "Planned"})
            with allure.step('2. Change the Season to Rabi/Winter.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_031 step 2
                test_flow_steps.append({"step": '2. Change the Season to Rabi/Winter.', "status": "Planned"})
            with allure.step('3 Check the dependent filters.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_031 step 3
                test_flow_steps.append({"step": '3 Check the dependent filters.', "status": "Planned"})
            with allure.step('Verify expected result: The Business Unit, Location, Role Level, and Crop filters should reset to All/default and reload options for the selected Season. The Year should remain unchanged.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_031
                test_flow_steps.append({"step": 'Verify: The Business Unit, Location, Role Level, and Crop filters should reset to All/default and reload options for the selected Season. The Year should remain unchanged.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_031_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_032 -- Changing Business Unit refreshes Location, Role, Crop')
    def test_ONBOARDPOS_TC_032(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab is open, and Business Unit, Location, Role Level, and Crop filters are selected
        Test Data: BU changed TestTeam -> Test Prathamesh OPT (347)( example )
        Expected Result: The Location, Role Level, and Crop filters should reset to All/default and reload options for the newly selected Business Unit. The Year and Season should remain unchanged."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select a Business Unit.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_032 step 1
                test_flow_steps.append({"step": '1. Select a Business Unit.', "status": "Planned"})
            with allure.step('2. Change the Business Unit to Test Prathamesh OPT (347).'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_032 step 2
                test_flow_steps.append({"step": '2. Change the Business Unit to Test Prathamesh OPT (347).', "status": "Planned"})
            with allure.step('3. Check the Location, Role Level, and Crop filters.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_032 step 3
                test_flow_steps.append({"step": '3. Check the Location, Role Level, and Crop filters.', "status": "Planned"})
            with allure.step('Verify expected result: The Location, Role Level, and Crop filters should reset to All/default and reload options for the newly selected Business Unit. The Year and Season should remain unchanged.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_032
                test_flow_steps.append({"step": 'Verify: The Location, Role Level, and Crop filters should reset to All/default and reload options for the newly selected Business Unit. The Year and Season should remain unchanged.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_032_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_033 -- Changing Location refreshes Role and Crop')
    def test_ONBOARDPOS_TC_033(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab is open, and Location, Role Level, and Crop filters are selected.
        Test Data: Location changed Jaggaram -> Katkuru( example )
        Expected Result: The Role Level and Crop filters should reset to All/default and reload options for the newly selected Location. The other filters should remain unchanged."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select a Location.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_033 step 1
                test_flow_steps.append({"step": '1. Select a Location.', "status": "Planned"})
            with allure.step('2. Change the Village from Jaggaram to Katkuru.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_033 step 2
                test_flow_steps.append({"step": '2. Change the Village from Jaggaram to Katkuru.', "status": "Planned"})
            with allure.step('3. Check the Role Level and Crop filters.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_033 step 3
                test_flow_steps.append({"step": '3. Check the Role Level and Crop filters.', "status": "Planned"})
            with allure.step('Verify expected result: The Role Level and Crop filters should reset to All/default and reload options for the newly selected Location. The other filters should remain unchanged.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_033
                test_flow_steps.append({"step": 'Verify: The Role Level and Crop filters should reset to All/default and reload options for the newly selected Location. The other filters should remain unchanged.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_033_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_034 -- Changing Role refreshes Crop')
    def test_ONBOARDPOS_TC_034(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab is open, and Role Level and Crop filters are selected.
        Test Data: Role changed ram user -> vikas( example )
        Expected Result: The Crop filter should reset to All/default and show the crop options for the newly selected Role. All other filters should remain unchanged."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1.Select a Role Level.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_034 step 1
                test_flow_steps.append({"step": '1.Select a Role Level.', "status": "Planned"})
            with allure.step('2. Select a Crop.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_034 step 2
                test_flow_steps.append({"step": '2. Select a Crop.', "status": "Planned"})
            with allure.step('3. Change the Role Level from ram user to vikas.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_034 step 3
                test_flow_steps.append({"step": '3. Change the Role Level from ram user to vikas.', "status": "Planned"})
            with allure.step('4. Check the Crop filter.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_034 step 4
                test_flow_steps.append({"step": '4. Check the Crop filter.', "status": "Planned"})
            with allure.step('Verify expected result: The Crop filter should reset to All/default and show the crop options for the newly selected Role. All other filters should remain unchanged.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_034
                test_flow_steps.append({"step": 'Verify: The Crop filter should reset to All/default and show the crop options for the newly selected Role. All other filters should remain unchanged.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_034_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_035 -- Search historical farmer by name')
    def test_ONBOARDPOS_TC_035(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open with data
        Test Data: Search text = "Pramod"( example )
        Expected Result: List filters in real time to farmers matching "Pramod"; matching text is shown; count updates."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap the search box (Search by Farmer Info, Crop, Location)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_035 step 1
                test_flow_steps.append({"step": '1. Tap the search box (Search by Farmer Info, Crop, Location)', "status": "Planned"})
            with allure.step('2. Type "Pramod"'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_035 step 2
                test_flow_steps.append({"step": '2. Type "Pramod"', "status": "Planned"})
            with allure.step('3. Observe results'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_035 step 3
                test_flow_steps.append({"step": '3. Observe results', "status": "Planned"})
            with allure.step('Verify expected result: List filters in real time to farmers matching "Pramod"; matching text is shown; count updates.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_035
                test_flow_steps.append({"step": 'Verify: List filters in real time to farmers matching "Pramod"; matching text is shown; count updates.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_035_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_036 -- Search historical farmer by mobile number')
    def test_ONBOARDPOS_TC_036(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open
        Test Data: Search text = "5550852538"( example )
        Expected Result: Farmer with the matching mobile number is displayed."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Type "5550852538" in the search box'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_036 step 1
                test_flow_steps.append({"step": '1. Type "5550852538" in the search box', "status": "Planned"})
            with allure.step('2. Observe results'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_036 step 2
                test_flow_steps.append({"step": '2. Observe results', "status": "Planned"})
            with allure.step('Verify expected result: Farmer with the matching mobile number is displayed.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_036
                test_flow_steps.append({"step": 'Verify: Farmer with the matching mobile number is displayed.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_036_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_037 -- Verify loading of the next page while scrolling')
    def test_ONBOARDPOS_TC_037(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab has more records than one page
        Test Data: Total Records e.g. 10/60( example )
        Expected Result: The next set of records should load and appear in the list. The displayed count should increase (e.g., 10 to 20), with no duplicate records."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Scroll to the bottom of the list.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_037 step 1
                test_flow_steps.append({"step": '1. Scroll to the bottom of the list.', "status": "Planned"})
            with allure.step('2. Wait for the next set of records to load.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_037 step 2
                test_flow_steps.append({"step": '2. Wait for the next set of records to load.', "status": "Planned"})
            with allure.step('3. Check the record count and newly loaded rows.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_037 step 3
                test_flow_steps.append({"step": '3. Check the record count and newly loaded rows.', "status": "Planned"})
            with allure.step('Verify expected result: The next set of records should load and appear in the list. The displayed count should increase (e.g., 10 to 20), with no duplicate records.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_037
                test_flow_steps.append({"step": 'Verify: The next set of records should load and appear in the list. The displayed count should increase (e.g., 10 to 20), with no duplicate records.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_037_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_039 -- Reset / Clear all filters restores full historical list')
    def test_ONBOARDPOS_TC_039(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab with several filters applied
        Test Data: Multiple filters applied then cleared( example )
        Expected Result: All filters return to default (All); the full historical list and original Total Records count are restored."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply Year, Season, BU, Crop filters'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_039 step 1
                test_flow_steps.append({"step": '1. Apply Year, Season, BU, Crop filters', "status": "Planned"})
            with allure.step('2. Tap "Clear all" in each filter (or Reset)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_039 step 2
                test_flow_steps.append({"step": '2. Tap "Clear all" in each filter (or Reset)', "status": "Planned"})
            with allure.step('3. Observe list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_039 step 3
                test_flow_steps.append({"step": '3. Observe list', "status": "Planned"})
            with allure.step('Verify expected result: All filters return to default (All); the full historical list and original Total Records count are restored.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_039
                test_flow_steps.append({"step": 'Verify: All filters return to default (All); the full historical list and original Total Records count are restored.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_039_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_040 -- Pull-to-refresh reloads historical list')
    def test_ONBOARDPOS_TC_040(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open
        Test Data: -
        Expected Result: A loading indicator appears and the list reloads with the latest server data."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Pull down from the top of the list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_040 step 1
                test_flow_steps.append({"step": '1. Pull down from the top of the list', "status": "Planned"})
            with allure.step('2. Release to refresh'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_040 step 2
                test_flow_steps.append({"step": '2. Release to refresh', "status": "Planned"})
            with allure.step('Verify expected result: A loading indicator appears and the list reloads with the latest server data.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_040
                test_flow_steps.append({"step": 'Verify: A loading indicator appears and the list reloads with the latest server data.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_040_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_041 -- Multiple filter combination returns correct subset')
    def test_ONBOARDPOS_TC_041(self, driver):
        """Test Type: Positive
        Preconditions: Historical tab open
        Test Data: Year=2024 + Season=Rabi + BU=TestTeam + Crop=Cotton
        Expected Result: List reflects the intersection of all four filters; only matching historical farmers are shown."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select Year=2024'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_041 step 1
                test_flow_steps.append({"step": '1. Select Year=2024', "status": "Planned"})
            with allure.step('2. Select Season=Rabi/Winter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_041 step 2
                test_flow_steps.append({"step": '2. Select Season=Rabi/Winter', "status": "Planned"})
            with allure.step('3. Select Business Unit=TestTeam (220)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_041 step 3
                test_flow_steps.append({"step": '3. Select Business Unit=TestTeam (220)', "status": "Planned"})
            with allure.step('4. Select Crop=Cotton'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_041 step 4
                test_flow_steps.append({"step": '4. Select Crop=Cotton', "status": "Planned"})
            with allure.step('5. Observe list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_041 step 5
                test_flow_steps.append({"step": '5. Observe list', "status": "Planned"})
            with allure.step('Verify expected result: List reflects the intersection of all four filters; only matching historical farmers are shown.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_041
                test_flow_steps.append({"step": 'Verify: List reflects the intersection of all four filters; only matching historical farmers are shown.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_041_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_042 -- Historical API returns correct payload (season/year params)')
    def test_ONBOARDPOS_TC_042(self, driver):
        """Test Type: Positive
        Preconditions: Network inspector attached; Historical tab open
        Test Data: API: GET historical farmers?year=2024&season=Rabi
        Expected Result: Request contains correct year/season/BU params; HTTP 200; response farmer records match the list rendered on screen."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply Year=2024, Season=Rabi'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_042 step 1
                test_flow_steps.append({"step": '1. Apply Year=2024, Season=Rabi', "status": "Planned"})
            with allure.step('2. Capture the list API request/response'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_042 step 2
                test_flow_steps.append({"step": '2. Capture the list API request/response', "status": "Planned"})
            with allure.step('3. Validate params and body'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_042 step 3
                test_flow_steps.append({"step": '3. Validate params and body', "status": "Planned"})
            with allure.step('Verify expected result: Request contains correct year/season/BU params; HTTP 200; response farmer records match the list rendered on screen.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_042
                test_flow_steps.append({"step": 'Verify: Request contains correct year/season/BU params; HTTP 200; response farmer records match the list rendered on screen.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_042_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_043 -- Database matches historical list & records are immutable')
    def test_ONBOARDPOS_TC_043(self, driver):
        """Test Type: Positive
        Preconditions: DB read access; a historical farmer visible
        Test Data: DB farmers/crops tables for 2024
        Expected Result: DB values (name, crop, area, season) match the UI; historical rows are not altered by current-season edits (REQ-12)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Note farmer ID/name from Historical list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_043 step 1
                test_flow_steps.append({"step": '1. Note farmer ID/name from Historical list', "status": "Planned"})
            with allure.step('2. Query the DB for that season record'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_043 step 2
                test_flow_steps.append({"step": '2. Query the DB for that season record', "status": "Planned"})
            with allure.step('3. Compare fields'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_043 step 3
                test_flow_steps.append({"step": '3. Compare fields', "status": "Planned"})
            with allure.step('Verify expected result: DB values (name, crop, area, season) match the UI; historical rows are not altered by current-season edits (REQ-12).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_043
                test_flow_steps.append({"step": 'Verify: DB values (name, crop, area, season) match the UI; historical rows are not altered by current-season edits (REQ-12).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_043_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_044 -- No Data / empty result screen for filter with no records')
    def test_ONBOARDPOS_TC_044(self, driver):
        """Test Type: Negative
        Preconditions: Historical tab open
        Test Data: Year=2023 + Crop=Oil Palm (no data)( example )
        Expected Result: A "No data found." empty state is shown; Total Records shows 0; no stale rows remain."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply a filter combination known to have no records'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_044 step 1
                test_flow_steps.append({"step": '1. Apply a filter combination known to have no records', "status": "Planned"})
            with allure.step('2. Observe the list area'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_044 step 2
                test_flow_steps.append({"step": '2. Observe the list area', "status": "Planned"})
            with allure.step('Verify expected result: A "No data found." empty state is shown; Total Records shows 0; no stale rows remain.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_044
                test_flow_steps.append({"step": 'Verify: A "No data found." empty state is shown; Total Records shows 0; no stale rows remain.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_044_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_045 -- Search with non-existent term shows empty result')
    def test_ONBOARDPOS_TC_045(self, driver):
        """Test Type: Negative
        Preconditions: Historical tab open
        Test Data: Search text = "Zzzz999"( example )
        Expected Result: No records are listed and an appropriate empty/no-results message is displayed."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Type "Zzzz999" in the search box'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_045 step 1
                test_flow_steps.append({"step": '1. Type "Zzzz999" in the search box', "status": "Planned"})
            with allure.step('2. Observe results'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_045 step 2
                test_flow_steps.append({"step": '2. Observe results', "status": "Planned"})
            with allure.step('Verify expected result: No records are listed and an appropriate empty/no-results message is displayed.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_045
                test_flow_steps.append({"step": 'Verify: No records are listed and an appropriate empty/no-results message is displayed.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_045_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_046 -- Edit/Delete Farmer are NOT available for historical farmer')
    def test_ONBOARDPOS_TC_046(self, driver):
        """Test Type: Negative
        Preconditions: Historical tab open
        Test Data: Any historical farmer record
        Expected Result: Only "View Farmer Details" is offered; Edit Farmer and Delete Farmer actions are not present for historical records (REQ-12)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap a historical farmer / its three-dot or row'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_046 step 1
                test_flow_steps.append({"step": '1. Tap a historical farmer / its three-dot or row', "status": "Planned"})
            with allure.step('2. Observe available options'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_046 step 2
                test_flow_steps.append({"step": '2. Observe available options', "status": "Planned"})
            with allure.step('Verify expected result: Only "View Farmer Details" is offered; Edit Farmer and Delete Farmer actions are not present for historical records (REQ-12).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_046
                test_flow_steps.append({"step": 'Verify: Only "View Farmer Details" is offered; Edit Farmer and Delete Farmer actions are not present for historical records (REQ-12).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_046_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_047 -- Add Farmer(s) offers Add existing / Add New Farmer")
    def test_ONBOARDPOS_TC_047(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Tap the \"+ Add\" FAB"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_047 step 1
                test_flow_steps.append({"step": "1. Tap the \"+ Add\" FAB", "status": "Planned"})
            with allure.step("2. Observe the \"Add Farmer(s)\" bottom"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_047 step 2
                test_flow_steps.append({"step": "2. Observe the \"Add Farmer(s)\" bottom", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_047_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_048 -- Search existing farmer by mobile - farmer exists (Add Farm / View Existing Farms)")
    def test_ONBOARDPOS_TC_048(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Enter mobile +91 9618574550"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_048 step 1
                test_flow_steps.append({"step": "1. Enter mobile +91 9618574550", "status": "Planned"})
            with allure.step("2. Tap Search Farmer"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_048 step 2
                test_flow_steps.append({"step": "2. Tap Search Farmer", "status": "Planned"})
            with allure.step("3. Observe the result card"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_048 step 3
                test_flow_steps.append({"step": "3. Observe the result card", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_048_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_049 -- View Existing Farms shows completed farms with season & crop id")
    def test_ONBOARDPOS_TC_049(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Tap View Existing Farms"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_049 step 1
                test_flow_steps.append({"step": "1. Tap View Existing Farms", "status": "Planned"})
            with allure.step("2. Observe farm cards"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_049 step 2
                test_flow_steps.append({"step": "2. Observe farm cards", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_049_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_050 -- Move to New Season then Add Crop for completed farm (REQ-14/15)")
    def test_ONBOARDPOS_TC_050(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. From View Existing Farms tap \"Move to new Season\""):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_050 step 1
                test_flow_steps.append({"step": "1. From View Existing Farms tap \"Move to new Season\"", "status": "Planned"})
            with allure.step("2. Select farm(s) via checkboxes"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_050 step 2
                test_flow_steps.append({"step": "2. Select farm(s) via checkboxes", "status": "Planned"})
            with allure.step("3. Tap Add Crop and enter new-season crop"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_050 step 3
                test_flow_steps.append({"step": "3. Tap Add Crop and enter new-season crop", "status": "Planned"})
            with allure.step("4. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_050 step 4
                test_flow_steps.append({"step": "4. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_050_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_051 -- Add New Farmer when mobile not found")
    def test_ONBOARDPOS_TC_051(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Enter an unregistered mobile and Search Farmer"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_051 step 1
                test_flow_steps.append({"step": "1. Enter an unregistered mobile and Search Farmer", "status": "Planned"})
            with allure.step("2. On \"No Farmer found.!\" tap Add Farmer"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_051 step 2
                test_flow_steps.append({"step": "2. On \"No Farmer found.!\" tap Add Farmer", "status": "Planned"})
            with allure.step("3. Fill Farmer Name, Business Unit, Field Agent"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_051 step 3
                test_flow_steps.append({"step": "3. Fill Farmer Name, Business Unit, Field Agent", "status": "Planned"})
            with allure.step("4. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_051 step 4
                test_flow_steps.append({"step": "4. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_051_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_052 -- Complete new-farmer onboarding: Add Farmer → Add Farm → Determine Boundary → Add Crop")
    def test_ONBOARDPOS_TC_052(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
            add_farmer_name_input(driver, self, test_flow_steps)
            add_farmer_phone_input(driver, self, test_flow_steps)
            field_agent_dropdown(driver, self, test_flow_steps)
            field_agent_dropdown_item(driver, self, test_flow_steps)
            submit_button_add_farmer(driver, self, test_flow_steps)
            submit_button_add_farm(driver, self, test_flow_steps)
            draw_boundary_buton_on_modal(driver, self, test_flow_steps)
            draw_boundary_on_map(driver, self, test_flow_steps)
            save_boundary_button(driver, self, test_flow_steps)
            crop_name_dropdown(driver, self, test_flow_steps)
            time.sleep(2)
            crop_name_search_input(driver, self, test_flow_steps)
            time.sleep(2)
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            sowing_date_input(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_052_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - New')
    @allure.title('ONBOARDPOS_TC_052 (Variant 2) -- Complete new farmer onboarding with the Progressive Farmer checkbox selected: Add Farmer ? Add Farm ? Add Crop ? Add Boundary')
    def test_ONBOARDPOS_TC_052_dup2(self, driver):
        """Test Type: Positive
        Preconditions: Add New Farmer selected
        Test Data: Farmer=Test farmer; BU=TestTeam (220); Field Agent=ram user; Farm=Test farmer Farm 1; Crop=Cotton( example )
        Expected Result: Farmer onboarding is completed successfully. The farmer, farm, boundary, and crop are created and linked correctly. The farmer appears in the Active Farmer list with the Progressive Farmer icon displayed."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Enter the farmer's name and mobile number, select the Business Unit and Field Agent, and check the Progressive Farmer checkbox."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_052 step 1
                test_flow_steps.append({"step": "1. Enter the farmer's name and mobile number, select the Business Unit and Field Agent, and check the Progressive Farmer checkbox.", "status": "Planned"})
            with allure.step('2. Click Submit.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_052 step 2
                test_flow_steps.append({"step": '2. Click Submit.', "status": "Planned"})
            with allure.step('3. Enter the farm name, acreage, and land unit, then click Submit.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_052 step 3
                test_flow_steps.append({"step": '3. Enter the farm name, acreage, and land unit, then click Submit.', "status": "Planned"})
            with allure.step('4. Select Draw on Map to determine the boundary, draw the boundary, and save it.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_052 step 4
                test_flow_steps.append({"step": '4. Select Draw on Map to determine the boundary, draw the boundary, and save it.', "status": "Planned"})
            with allure.step('5. Add the Cotton crop and click Submit.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_052 step 5
                test_flow_steps.append({"step": '5. Add the Cotton crop and click Submit.', "status": "Planned"})
            with allure.step('6. Navigate to the Active Farmer list and verify the newly added farmer.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_052 step 6
                test_flow_steps.append({"step": '6. Navigate to the Active Farmer list and verify the newly added farmer.', "status": "Planned"})
            with allure.step('Verify expected result: Farmer onboarding is completed successfully. The farmer, farm, boundary, and crop are created and linked correctly. The farmer appears in the Active Farmer list with the Progressive Farmer icon displayed.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_052
                test_flow_steps.append({"step": 'Verify: Farmer onboarding is completed successfully. The farmer, farm, boundary, and crop are created and linked correctly. The farmer appears in the Active Farmer list with the Progressive Farmer icon displayed.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_052_dup2_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_053 -- Add Farmer from Dashboard follows the updated onboarding sequence")
    def test_ONBOARDPOS_TC_053(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
            add_farmer_name_input(driver, self, test_flow_steps)
            add_farmer_phone_input(driver, self, test_flow_steps)
            field_agent_dropdown(driver, self, test_flow_steps)
            field_agent_dropdown_item(driver, self, test_flow_steps)
            submit_button_add_farmer(driver, self, test_flow_steps)
            submit_button_add_farm(driver, self, test_flow_steps)
            draw_boundary_buton_on_modal(driver, self, test_flow_steps)
            draw_boundary_on_map(driver, self, test_flow_steps)
            save_boundary_button(driver, self, test_flow_steps)
            crop_name_dropdown(driver, self, test_flow_steps)
            time.sleep(2)
            crop_name_search_input(driver, self, test_flow_steps)
            time.sleep(2)
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_053_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_054 -- Farmer Name mandatory on Add Farmer")
    def test_ONBOARDPOS_TC_054(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Leave Farmer Name empty"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_054 step 1
                test_flow_steps.append({"step": "1. Leave Farmer Name empty", "status": "Planned"})
            with allure.step("2. Fill others"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_054 step 2
                test_flow_steps.append({"step": "2. Fill others", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_054 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_054_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_055 -- Business Unit and Field Agent mandatory on Add Farmer")
    def test_ONBOARDPOS_TC_055(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Fill Name and Mobile"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_055 step 1
                test_flow_steps.append({"step": "1. Fill Name and Mobile", "status": "Planned"})
            with allure.step("2. Leave Business Unit and Field Agent unselected"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_055 step 2
                test_flow_steps.append({"step": "2. Leave Business Unit and Field Agent unselected", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_055 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_055_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_056 -- Invalid mobile number rejected (length/format)")
    def test_ONBOARDPOS_TC_056(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Enter a 5-digit mobile and try Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_056 step 1
                test_flow_steps.append({"step": "1. Enter a 5-digit mobile and try Submit", "status": "Planned"})
            with allure.step("2. Enter a 14-digit mobile and try Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_056 step 2
                test_flow_steps.append({"step": "2. Enter a 14-digit mobile and try Submit", "status": "Planned"})
            with allure.step("3. Enter letters in mobile"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_056 step 3
                test_flow_steps.append({"step": "3. Enter letters in mobile", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_056_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_057 -- Search with empty mobile is blocked")
    def test_ONBOARDPOS_TC_057(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Leave the mobile field empty"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_057 step 1
                test_flow_steps.append({"step": "1. Leave the mobile field empty", "status": "Planned"})
            with allure.step("2. Tap Search Farmer"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_057 step 2
                test_flow_steps.append({"step": "2. Tap Search Farmer", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_057_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_058 -- Duplicate mobile prevents creating a second new farmer")
    def test_ONBOARDPOS_TC_058(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Enter a mobile that already belongs to a farmer"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_058 step 1
                test_flow_steps.append({"step": "1. Enter a mobile that already belongs to a farmer", "status": "Planned"})
            with allure.step("2. Search and attempt Add New Farmer with same number"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_058 step 2
                test_flow_steps.append({"step": "2. Search and attempt Add New Farmer with same number", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_058_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_059 -- Add Farm from Active farms with name, acreage and land unit")
    def test_ONBOARDPOS_TC_059(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Enter Farm Name"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_059 step 1
                test_flow_steps.append({"step": "1. Enter Farm Name", "status": "Planned"})
            with allure.step("2. Enter Acreage 1.43"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_059 step 2
                test_flow_steps.append({"step": "2. Enter Acreage 1.43", "status": "Planned"})
            with allure.step("3. Select Land Unit=Acre"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_059 step 3
                test_flow_steps.append({"step": "3. Select Land Unit=Acre", "status": "Planned"})
            with allure.step("4. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_059 step 4
                test_flow_steps.append({"step": "4. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_059_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_060 -- Add Farm from empty state (Add Farm signboard)")
    def test_ONBOARDPOS_TC_060(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. On the empty-farm screen tap \"+ Add Farm\""):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_060 step 1
                test_flow_steps.append({"step": "1. On the empty-farm screen tap \"+ Add Farm\"", "status": "Planned"})
            with allure.step("2. Complete the Add Farm form"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_060 step 2
                test_flow_steps.append({"step": "2. Complete the Add Farm form", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_060 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_060_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_061 -- Land Unit options selectable (Hectare/Squareyard/Acre/Guntha)")
    def test_ONBOARDPOS_TC_061(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open Land Unit dropdown"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_061 step 1
                test_flow_steps.append({"step": "1. Open Land Unit dropdown", "status": "Planned"})
            with allure.step("2. Select Hectare, then Squareyard, then Guntha, then Acre"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_061 step 2
                test_flow_steps.append({"step": "2. Select Hectare, then Squareyard, then Guntha, then Acre", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_061_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_062 -- Farm Name mandatory")
    def test_ONBOARDPOS_TC_062(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Leave Farm Name empty"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_062 step 1
                test_flow_steps.append({"step": "1. Leave Farm Name empty", "status": "Planned"})
            with allure.step("2. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_062 step 2
                test_flow_steps.append({"step": "2. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_062_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_063 -- Acreage zero/blank/invalid handled")
    def test_ONBOARDPOS_TC_063(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Submit with Acreage 0"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_063 step 1
                test_flow_steps.append({"step": "1. Submit with Acreage 0", "status": "Planned"})
            with allure.step("2. Submit with blank Acreage"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_063 step 2
                test_flow_steps.append({"step": "2. Submit with blank Acreage", "status": "Planned"})
            with allure.step("3. Submit with -1"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_063 step 3
                test_flow_steps.append({"step": "3. Submit with -1", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_063_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_064 -- Duplicate farm name for same farmer prevented/warned")
    def test_ONBOARDPOS_TC_064(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Add another farm with the same name for the same farmer"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_064 step 1
                test_flow_steps.append({"step": "1. Add another farm with the same name for the same farmer", "status": "Planned"})
            with allure.step("2. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_064 step 2
                test_flow_steps.append({"step": "2. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_064_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_065 -- Add a seasonal crop with duration and sowing type from Active farm")
    def test_ONBOARDPOS_TC_065(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open Add Crop for the farm"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_065 step 1
                test_flow_steps.append({"step": "1. Open Add Crop for the farm", "status": "Planned"})
            with allure.step("2. Select Crop Name = Brinjal"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_065 step 2
                test_flow_steps.append({"step": "2. Select Crop Name = Brinjal", "status": "Planned"})
            with allure.step("3. Select Crop Duration = Short (80 Days)"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_065 step 3
                test_flow_steps.append({"step": "3. Select Crop Duration = Short (80 Days)", "status": "Planned"})
            with allure.step("4. Select Sowing Type = Direct Sowing"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_065 step 4
                test_flow_steps.append({"step": "4. Select Sowing Type = Direct Sowing", "status": "Planned"})
            with allure.step("5. Pick Sowing Date 27/07/2026 and Est. Harvest Date 15/10/2026"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_065 step 5
                test_flow_steps.append({"step": "5. Pick Sowing Date 27/07/2026 and Est. Harvest Date 15/10/2026", "status": "Planned"})
            with allure.step("6. Tap Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_065 step 6
                test_flow_steps.append({"step": "6. Tap Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_065_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_066 -- Add a perennial crop with Plantation Date")
    def test_ONBOARDPOS_TC_066(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            crop_name_dropdown(driver, self, test_flow_steps)
            perennial_crop_name_item(driver, self, test_flow_steps)
            plantation_date(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_066_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_067 -- Add an Unknown crop with minimal fields")
    def test_ONBOARDPOS_TC_067(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open Add Crop"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_067 step 1
                test_flow_steps.append({"step": "1. Open Add Crop", "status": "Planned"})
            with allure.step("2. Select Crop Name = Unknown"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_067 step 2
                test_flow_steps.append({"step": "2. Select Crop Name = Unknown", "status": "Planned"})
            with allure.step("3. Observe only minimal fields (Crop Name, Sowing Date, Est. Harvest Date)"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_067 step 3
                test_flow_steps.append({"step": "3. Observe only minimal fields (Crop Name, Sowing Date, Est. Harvest Date)", "status": "Planned"})
            with allure.step("4. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_067 step 4
                test_flow_steps.append({"step": "4. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_067_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_068 -- Skip crop (No Crop) during onboarding")
    def test_ONBOARDPOS_TC_068(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
            add_farmer_name_input(driver, self, test_flow_steps)
            add_farmer_phone_input(driver, self, test_flow_steps)
            field_agent_dropdown(driver, self, test_flow_steps)
            field_agent_dropdown_item(driver, self, test_flow_steps)
            submit_button_add_farmer(driver, self, test_flow_steps)
            submit_button_add_farm(driver, self, test_flow_steps)
            draw_boundary_buton_on_modal(driver, self, test_flow_steps)
            draw_boundary_on_map(driver, self, test_flow_steps)
            save_boundary_button(driver, self, test_flow_steps)
            skip_crop(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_068_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_069 -- Add crop with Intercrop details")
    def test_ONBOARDPOS_TC_069(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            crop_name_dropdown(driver, self, test_flow_steps)
            perennial_crop_name_item(driver, self, test_flow_steps)
            plantation_date(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            inter_crop_name_dropdown(driver, self, test_flow_steps)
            time.sleep(2)
            inter_crop_name_search_input(driver, self, test_flow_steps)
            time.sleep(2)
            inter_crop_name_item(driver, self, test_flow_steps)
            inter_crop_short_duration_button(driver, self, test_flow_steps)
            inter_crop_sowing_date_input(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_069_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_070 -- Add Sugarcane Plant Crop with duration")
    def test_ONBOARDPOS_TC_070(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select Crop Name = Sugarcane"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_070 step 1
                test_flow_steps.append({"step": "1. Select Crop Name = Sugarcane", "status": "Planned"})
            with allure.step("2. Select Crop Duration = Medium (360 Days)"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_070 step 2
                test_flow_steps.append({"step": "2. Select Crop Duration = Medium (360 Days)", "status": "Planned"})
            with allure.step("3. Select Sowing Type = Plant Crop"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_070 step 3
                test_flow_steps.append({"step": "3. Select Sowing Type = Plant Crop", "status": "Planned"})
            with allure.step("4. Pick Plantation Date and Est. Harvest Date"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_070 step 4
                test_flow_steps.append({"step": "4. Pick Plantation Date and Est. Harvest Date", "status": "Planned"})
            with allure.step("5. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_070 step 5
                test_flow_steps.append({"step": "5. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_070_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_071 -- Add Sugarcane Ratoon Crop R1 with Previous Harvest Date")
    def test_ONBOARDPOS_TC_071(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select Crop Name = Sugarcane"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_071 step 1
                test_flow_steps.append({"step": "1. Select Crop Name = Sugarcane", "status": "Planned"})
            with allure.step("2. Select Sowing Type = Ratoon Crop"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_071 step 2
                test_flow_steps.append({"step": "2. Select Sowing Type = Ratoon Crop", "status": "Planned"})
            with allure.step("3. Observe R Cycle field appears"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_071 step 3
                test_flow_steps.append({"step": "3. Observe R Cycle field appears", "status": "Planned"})
            with allure.step("4. Select R Cycle = R1"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_071 step 4
                test_flow_steps.append({"step": "4. Select R Cycle = R1", "status": "Planned"})
            with allure.step("5. Pick Previous Harvest Date 01/03/2026 and Est. Harvest Date"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_071 step 5
                test_flow_steps.append({"step": "5. Pick Previous Harvest Date 01/03/2026 and Est. Harvest Date", "status": "Planned"})
            with allure.step("6. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_071 step 6
                test_flow_steps.append({"step": "6. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_071_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_072 -- Add Sugarcane Ratoon R2 and R3 variants")
    def test_ONBOARDPOS_TC_072(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Add Sugarcane Ratoon Crop with R Cycle=R2 and previous harvest; Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_072 step 1
                test_flow_steps.append({"step": "1. Add Sugarcane Ratoon Crop with R Cycle=R2 and previous harvest; Submit", "status": "Planned"})
            with allure.step("2. On another farm add Sugarcane Ratoon Crop with R Cycle=R3; Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_072 step 2
                test_flow_steps.append({"step": "2. On another farm add Sugarcane Ratoon Crop with R Cycle=R3; Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_072_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_073 -- Sugarcane as an inter-crop supports Ratoon R Cycle")
    def test_ONBOARDPOS_TC_073(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select main perennial crop + Plantation Date"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_073 step 1
                test_flow_steps.append({"step": "1. Select main perennial crop + Plantation Date", "status": "Planned"})
            with allure.step("2. Select Inter-Crop Name=Sugarcane"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_073 step 2
                test_flow_steps.append({"step": "2. Select Inter-Crop Name=Sugarcane", "status": "Planned"})
            with allure.step("3. Select Inter-Crop Sowing Type=Ratoon Crop"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_073 step 3
                test_flow_steps.append({"step": "3. Select Inter-Crop Sowing Type=Ratoon Crop", "status": "Planned"})
            with allure.step("4. Select Inter-Crop R Cycle=R1 and Inter-Crop Previous Harvest Date"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_073 step 4
                test_flow_steps.append({"step": "4. Select Inter-Crop R Cycle=R1 and Inter-Crop Previous Harvest Date", "status": "Planned"})
            with allure.step("5. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_073 step 5
                test_flow_steps.append({"step": "5. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_073_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_074 -- Paddy duration options (Short/Medium/Long) with Transplanted date")
    def test_ONBOARDPOS_TC_074(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            crop_name_dropdown(driver, self, test_flow_steps)
            time.sleep(2)
            crop_name_search_input(driver, self, test_flow_steps)
            time.sleep(2)
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            transplanted_btn(driver, self, test_flow_steps)
            transplanted_date_inp(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_074_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_075 -- Select each Duration type (Early/Short/Medium/Long)")
    def test_ONBOARDPOS_TC_075(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. For a seasonal crop open the Crop Duration selector"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_075 step 1
                test_flow_steps.append({"step": "1. For a seasonal crop open the Crop Duration selector", "status": "Planned"})
            with allure.step("2. Select Early, then Short, then Medium, then Long in turn"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_075 step 2
                test_flow_steps.append({"step": "2. Select Early, then Short, then Medium, then Long in turn", "status": "Planned"})
            with allure.step("3. Observe the day-count label for each"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_075 step 3
                test_flow_steps.append({"step": "3. Observe the day-count label for each", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_075_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_076 -- Direct Sowing vs Transplanted toggle updates required fields")
    def test_ONBOARDPOS_TC_076(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select Sowing Type=Direct Sowing and observe fields"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_076 step 1
                test_flow_steps.append({"step": "1. Select Sowing Type=Direct Sowing and observe fields", "status": "Planned"})
            with allure.step("2. Switch to Transplanted and observe fields"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_076 step 2
                test_flow_steps.append({"step": "2. Switch to Transplanted and observe fields", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_076_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_077 -- After Add Farm, Determine the boundary screen shows all boundary methods")
    def test_ONBOARDPOS_TC_077(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Complete the Add Farmer form and Submit."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_077 step 1
                test_flow_steps.append({"step": "1. Complete the Add Farmer form and Submit.", "status": "Planned"})
            with allure.step("2. Complete the Add Farm form and Submit."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_077 step 2
                test_flow_steps.append({"step": "2. Complete the Add Farm form and Submit.", "status": "Planned"})
            with allure.step("3. Observe the Determine the boundary screen and its available methods."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_077 step 3
                test_flow_steps.append({"step": "3. Observe the Determine the boundary screen and its available methods.", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_077_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_078 -- Draw on Map opens boundary capture and proceeds to Add Crop after save")
    def test_ONBOARDPOS_TC_078(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
            add_farmer_name_input(driver, self, test_flow_steps)
            add_farmer_phone_input(driver, self, test_flow_steps)
            field_agent_dropdown(driver, self, test_flow_steps)
            field_agent_dropdown_item(driver, self, test_flow_steps)
            submit_button_add_farmer(driver, self, test_flow_steps)
            submit_button_add_farm(driver, self, test_flow_steps)
            draw_boundary_buton_on_modal(driver, self, test_flow_steps)
            draw_boundary_on_map(driver, self, test_flow_steps)
            save_boundary_button(driver, self, test_flow_steps)
            with allure.step("Verify Add Crop screen opens after saving boundary"):
                test_flow_steps.append({"step": "Verify Add Crop screen opens", "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_078_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_079 -- Search Location on Draw on map centers the map")
    def test_ONBOARDPOS_TC_079(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            draw_boundary_buton_on_modal(driver, self, test_flow_steps)
            search_input(driver, self, test_flow_steps)
            search_result(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_079_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_083 -- Self-intersecting / open polygon rejected on Draw on map")
    def test_ONBOARDPOS_TC_083(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Place only two points (cannot form area) or draw crossing edges"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_083 step 1
                test_flow_steps.append({"step": "1. Place only two points (cannot form area) or draw crossing edges", "status": "Planned"})
            with allure.step("2. Attempt Save Boundary"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_083 step 2
                test_flow_steps.append({"step": "2. Attempt Save Boundary", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_083_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_080 -- GPS accuracy indicator displayed during capture")
    def test_ONBOARDPOS_TC_080(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open a capture method"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_080 step 1
                test_flow_steps.append({"step": "1. Open a capture method", "status": "Planned"})
            with allure.step("2. Observe the Lat/Long/Acc header"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_080 step 2
                test_flow_steps.append({"step": "2. Observe the Lat/Long/Acc header", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_080_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_081 -- Poor GPS accuracy triggers relocate warning (Offline capture)")
    def test_ONBOARDPOS_TC_081(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Attempt to add a point when GPS accuracy is poor"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_081 step 1
                test_flow_steps.append({"step": "1. Attempt to add a point when GPS accuracy is poor", "status": "Planned"})
            with allure.step("2. Observe the response"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_081 step 2
                test_flow_steps.append({"step": "2. Observe the response", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_081_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_082 -- Save blocked when no boundary points captured")
    def test_ONBOARDPOS_TC_082(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open capture with zero points"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_082 step 1
                test_flow_steps.append({"step": "1. Open capture with zero points", "status": "Planned"})
            with allure.step("2. Attempt Save & Approve"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_082 step 2
                test_flow_steps.append({"step": "2. Attempt Save & Approve", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_082_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_084 -- Denying location permission handled gracefully")
    def test_ONBOARDPOS_TC_084(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open a capture method with location permission denied"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_084 step 1
                test_flow_steps.append({"step": "1. Open a capture method with location permission denied", "status": "Planned"})
            with allure.step("2. Observe behaviour"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_084 step 2
                test_flow_steps.append({"step": "2. Observe behaviour", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_084_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_085 -- Walk & Select opens boundary capture and proceeds to Add Crop after save")
    def test_ONBOARDPOS_TC_085(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Complete Add Farmer and Add Farm."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_085 step 1
                test_flow_steps.append({"step": "1. Complete Add Farmer and Add Farm.", "status": "Planned"})
            with allure.step("2. Select Walk & Select on the Determine the boundary screen."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_085 step 2
                test_flow_steps.append({"step": "2. Select Walk & Select on the Determine the boundary screen.", "status": "Planned"})
            with allure.step("3. Walk around the field and tap Add This Point at each corner."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_085 step 3
                test_flow_steps.append({"step": "3. Walk around the field and tap Add This Point at each corner.", "status": "Planned"})
            with allure.step("4. Use Undo if a wrong point is added."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_085 step 4
                test_flow_steps.append({"step": "4. Use Undo if a wrong point is added.", "status": "Planned"})
            with allure.step("5. Tap Save & Approve."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_085 step 5
                test_flow_steps.append({"step": "5. Tap Save & Approve.", "status": "Planned"})
            with allure.step("6. Verify the next screen."):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_085 step 6
                test_flow_steps.append({"step": "6. Verify the next screen.", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_085_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('View Farmer')
    @allure.title('ONBOARDPOS_TC_086 -- View Farmer Details from three-dot')
    def test_ONBOARDPOS_TC_086(self, driver):
        """Test Type: Positive
        Preconditions: Active farmer exists
        Test Data: Farmer Vineeth, ID 11867( example )
        Expected Result: Farmer Details shows avatar, name, Unique Farmer ID, Mobile, Assigned Field Agent, Preferred Language and Status (Accepted), with Edit Farmer and Delete Farmer actions."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open a farmer's three-dot / row"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_086 step 1
                test_flow_steps.append({"step": "1. Open a farmer's three-dot / row", "status": "Planned"})
            with allure.step('2. Tap View Farmer Details'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_086 step 2
                test_flow_steps.append({"step": '2. Tap View Farmer Details', "status": "Planned"})
            with allure.step('Verify expected result: Farmer Details shows avatar, name, Unique Farmer ID, Mobile, Assigned Field Agent, Preferred Language and Status (Accepted), with Edit Farmer and Delete Farmer actions.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_086
                test_flow_steps.append({"step": 'Verify: Farmer Details shows avatar, name, Unique Farmer ID, Mobile, Assigned Field Agent, Preferred Language and Status (Accepted), with Edit Farmer and Delete Farmer actions.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_086_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_087 -- Call farmer / field agent from details')
    def test_ONBOARDPOS_TC_087(self, driver):
        """Test Type: Positive
        Preconditions: Farmer Details open
        Test Data: Tap call icon
        Expected Result: The device dialer opens with the correct number prefilled (no auto-dial)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap the call icon next to Mobile Number / Field Agent'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_087 step 1
                test_flow_steps.append({"step": '1. Tap the call icon next to Mobile Number / Field Agent', "status": "Planned"})
            with allure.step('Verify expected result: The device dialer opens with the correct number prefilled (no auto-dial).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_087
                test_flow_steps.append({"step": 'Verify: The device dialer opens with the correct number prefilled (no auto-dial).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_087_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farmer')
    @allure.title('ONBOARDPOS_TC_088 -- Edit farmer name and mobile and Update')
    def test_ONBOARDPOS_TC_088(self, driver):
        """Test Type: Positive
        Preconditions: Farmer Details > Edit Farmer
        Test Data: Name Vineeth; Mobile +91 2739223633 -> updated( example )
        Expected Result: Farmer is updated; success feedback; new values reflected in details, list and DB."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open Edit Farmer'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_088 step 1
                test_flow_steps.append({"step": '1. Open Edit Farmer', "status": "Planned"})
            with allure.step('2. Change Name/Mobile'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_088 step 2
                test_flow_steps.append({"step": '2. Change Name/Mobile', "status": "Planned"})
            with allure.step('3. Tap Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_088 step 3
                test_flow_steps.append({"step": '3. Tap Update', "status": "Planned"})
            with allure.step('Verify expected result: Farmer is updated; success feedback; new values reflected in details, list and DB.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_088
                test_flow_steps.append({"step": 'Verify: Farmer is updated; success feedback; new values reflected in details, list and DB.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_088_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_089 -- Change Business Unit / Field Agent on Edit Farmer')
    def test_ONBOARDPOS_TC_089(self, driver):
        """Test Type: Positive
        Preconditions: Edit Farmer open
        Test Data: BU TestTeam; Field Agent ram user( example )
        Expected Result: The reassignment is saved; the farmer now appears under the new Business Unit/Field Agent."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Change Business Unit and Field Agent'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_089 step 1
                test_flow_steps.append({"step": '1. Change Business Unit and Field Agent', "status": "Planned"})
            with allure.step('2. Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_089 step 2
                test_flow_steps.append({"step": '2. Update', "status": "Planned"})
            with allure.step('Verify expected result: The reassignment is saved; the farmer now appears under the new Business Unit/Field Agent.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_089
                test_flow_steps.append({"step": 'Verify: The reassignment is saved; the farmer now appears under the new Business Unit/Field Agent.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_089_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_090 -- Mandatory fields cannot be cleared on Edit Farmer')
    def test_ONBOARDPOS_TC_090(self, driver):
        """Test Type: Negative
        Preconditions: Edit Farmer open
        Test Data: Name blank / Mobile blank
        Expected Result: Validation errors for the blank mandatory fields; update blocked."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Clear Farmer Name and Mobile'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_090 step 1
                test_flow_steps.append({"step": '1. Clear Farmer Name and Mobile', "status": "Planned"})
            with allure.step('2. Tap Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_090 step 2
                test_flow_steps.append({"step": '2. Tap Update', "status": "Planned"})
            with allure.step('Verify expected result: Validation errors for the blank mandatory fields; update blocked.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_090
                test_flow_steps.append({"step": 'Verify: Validation errors for the blank mandatory fields; update blocked.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_090_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_091 -- Invalid mobile on Edit Farmer rejected')
    def test_ONBOARDPOS_TC_091(self, driver):
        """Test Type: Negative
        Preconditions: Edit Farmer open
        Test Data: Mobile = 123 (invalid)
        Expected Result: Invalid mobile is rejected with a validation message; update blocked."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Enter an invalid mobile number'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_091 step 1
                test_flow_steps.append({"step": '1. Enter an invalid mobile number', "status": "Planned"})
            with allure.step('2. Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_091 step 2
                test_flow_steps.append({"step": '2. Update', "status": "Planned"})
            with allure.step('Verify expected result: Invalid mobile is rejected with a validation message; update blocked.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_091
                test_flow_steps.append({"step": 'Verify: Invalid mobile is rejected with a validation message; update blocked.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_091_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_092 -- Invalid name (only numbers/special chars) handled')
    def test_ONBOARDPOS_TC_092(self, driver):
        """Test Type: Negative
        Preconditions: Edit Farmer open
        Test Data: Name = "1234@@"
        Expected Result: Name validation rejects clearly invalid values or accepts per documented rule; no corruption."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Enter a numeric/special-only name'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_092 step 1
                test_flow_steps.append({"step": '1. Enter a numeric/special-only name', "status": "Planned"})
            with allure.step('2. Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_092 step 2
                test_flow_steps.append({"step": '2. Update', "status": "Planned"})
            with allure.step('Verify expected result: Name validation rejects clearly invalid values or accepts per documented rule; no corruption.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_092
                test_flow_steps.append({"step": 'Verify: Name validation rejects clearly invalid values or accepts per documented rule; no corruption.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_092_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farmer')
    @allure.title('ONBOARDPOS_TC_093 -- Delete an active farmer with confirmation')
    def test_ONBOARDPOS_TC_093(self, driver):
        """Test Type: Positive
        Preconditions: Farmer Details of an active farmer
        Test Data: Active farmer
        Expected Result: Farmer is deleted and removed from the Active list; success feedback shown."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Delete Farmer'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_093 step 1
                test_flow_steps.append({"step": '1. Tap Delete Farmer', "status": "Planned"})
            with allure.step('2. On "Are you sure you want to delete this farmer?" tap Yes'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_093 step 2
                test_flow_steps.append({"step": '2. On "Are you sure you want to delete this farmer?" tap Yes', "status": "Planned"})
            with allure.step('Verify expected result: Farmer is deleted and removed from the Active list; success feedback shown.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_093
                test_flow_steps.append({"step": 'Verify: Farmer is deleted and removed from the Active list; success feedback shown.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_093_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_094 -- Delete a pending farmer')
    def test_ONBOARDPOS_TC_094(self, driver):
        """Test Type: Positive
        Preconditions: Pending farmer with details open
        Test Data: Pending farmer
        Expected Result: Pending farmer is deleted and removed from the Pending list."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open a pending farmer'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_094 step 1
                test_flow_steps.append({"step": '1. Open a pending farmer', "status": "Planned"})
            with allure.step('2. Delete Farmer > Yes'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_094 step 2
                test_flow_steps.append({"step": '2. Delete Farmer > Yes', "status": "Planned"})
            with allure.step('Verify expected result: Pending farmer is deleted and removed from the Pending list.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_094
                test_flow_steps.append({"step": 'Verify: Pending farmer is deleted and removed from the Pending list.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_094_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_095 -- Cancel keeps the farmer')
    def test_ONBOARDPOS_TC_095(self, driver):
        """Test Type: Negative
        Preconditions: Delete confirmation open
        Test Data: Active farmer
        Expected Result: Farmer is not deleted and remains in the list."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Delete Farmer'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_095 step 1
                test_flow_steps.append({"step": '1. Tap Delete Farmer', "status": "Planned"})
            with allure.step('2. Tap Cancel'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_095 step 2
                test_flow_steps.append({"step": '2. Tap Cancel', "status": "Planned"})
            with allure.step('Verify expected result: Farmer is not deleted and remains in the list.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_095
                test_flow_steps.append({"step": 'Verify: Farmer is not deleted and remains in the list.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_095_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_096 -- Historical farmer cannot be deleted or edited')
    def test_ONBOARDPOS_TC_096(self, driver):
        """Test Type: Negative
        Preconditions: Historical tab open
        Test Data: Historical farmer record
        Expected Result: Only View Farmer Details is available; Delete Farmer and Edit Farmer are not offered for historical farmers (REQ-12)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open a historical farmer'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_096 step 1
                test_flow_steps.append({"step": '1. Open a historical farmer', "status": "Planned"})
            with allure.step('2. Look for Edit/Delete Farmer actions'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_096 step 2
                test_flow_steps.append({"step": '2. Look for Edit/Delete Farmer actions', "status": "Planned"})
            with allure.step('Verify expected result: Only View Farmer Details is available; Delete Farmer and Edit Farmer are not offered for historical farmers (REQ-12).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_096
                test_flow_steps.append({"step": 'Verify: Only View Farmer Details is available; Delete Farmer and Edit Farmer are not offered for historical farmers (REQ-12).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_096_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Three-Dot Menu')
    @allure.title('ONBOARDPOS_TC_097 -- Three-dot menu on a farm with crop and boundary shows full actions')
    def test_ONBOARDPOS_TC_097(self, driver):
        """Test Type: Positive
        Preconditions: Crops tab open; farm has both crop and drawn boundary
        Test Data: Farm: Maloth Ram Farm 3, 0.13 Acre with crop + boundary( example )
        Expected Result: Menu shows: Overview, Edit Farm, Delete Farm, Edit Crop, Delete Crop, Edit Boundary."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the Crops/farms list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_097 step 1
                test_flow_steps.append({"step": '1. Open the Crops/farms list', "status": "Planned"})
            with allure.step('2. Tap the three-dot icon on a farm that has a crop and a boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_097 step 2
                test_flow_steps.append({"step": '2. Tap the three-dot icon on a farm that has a crop and a boundary', "status": "Planned"})
            with allure.step('3. Observe the menu'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_097 step 3
                test_flow_steps.append({"step": '3. Observe the menu', "status": "Planned"})
            with allure.step('Verify expected result: Menu shows: Overview, Edit Farm, Delete Farm, Edit Crop, Delete Crop, Edit Boundary.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_097
                test_flow_steps.append({"step": 'Verify: Menu shows: Overview, Edit Farm, Delete Farm, Edit Crop, Delete Crop, Edit Boundary.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_097_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_098 -- Three-dot menu on a farm without crop/boundary shows Add options')
    def test_ONBOARDPOS_TC_098(self, driver):
        """Test Type: Positive
        Preconditions: Crops tab open; a farm exists without crop/boundary
        Test Data: Farm with no crop and no boundary
        Expected Result: Menu shows: Overview, Edit Farm, Delete Farm, Add Crop, Add Boundary (instead of Edit Crop/Delete Crop/Edit Boundary)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the hamburger menu.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_098 step 1
                test_flow_steps.append({"step": '1. Open the hamburger menu.', "status": "Planned"})
            with allure.step('2. Go to Profile Settings.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_098 step 2
                test_flow_steps.append({"step": '2. Go to Profile Settings.', "status": "Planned"})
            with allure.step('3. Select Pending Farms.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_098 step 3
                test_flow_steps.append({"step": '3. Select Pending Farms.', "status": "Planned"})
            with allure.step('4. Set the filter to Only Farms.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_098 step 4
                test_flow_steps.append({"step": '4. Set the filter to Only Farms.', "status": "Planned"})
            with allure.step('5. Tap the three-dot icon on a farm without a crop or boundary.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_098 step 5
                test_flow_steps.append({"step": '5. Tap the three-dot icon on a farm without a crop or boundary.', "status": "Planned"})
            with allure.step('6. Verify the displayed menu options.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_098 step 6
                test_flow_steps.append({"step": '6. Verify the displayed menu options.', "status": "Planned"})
            with allure.step('Verify expected result: Menu shows: Overview, Edit Farm, Delete Farm, Add Crop, Add Boundary (instead of Edit Crop/Delete Crop/Edit Boundary).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_098
                test_flow_steps.append({"step": 'Verify: Menu shows: Overview, Edit Farm, Delete Farm, Add Crop, Add Boundary (instead of Edit Crop/Delete Crop/Edit Boundary).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_098_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_099 -- Dismiss three-dot menu without selecting an action')
    def test_ONBOARDPOS_TC_099(self, driver):
        """Test Type: Positive
        Preconditions: Three-dot menu is open
        Test Data: -
        Expected Result: Menu closes with no change; user remains on the farms list."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the three-dot menu'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_099 step 1
                test_flow_steps.append({"step": '1. Open the three-dot menu', "status": "Planned"})
            with allure.step('2. Tap outside the menu / press back'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_099 step 2
                test_flow_steps.append({"step": '2. Tap outside the menu / press back', "status": "Planned"})
            with allure.step('Verify expected result: Menu closes with no change; user remains on the farms list.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_099
                test_flow_steps.append({"step": 'Verify: Menu closes with no change; user remains on the farms list.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_099_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_100 -- Each three-dot action navigates to the correct screen')
    def test_ONBOARDPOS_TC_100(self, driver):
        """Test Type: Positive
        Preconditions: Three-dot menu open on a farm with crop+boundary
        Test Data: -
        Expected Result: Each option opens its corresponding screen prefilled with the selected farm/crop context."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Overview -> verify Overview opens; go back'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_100 step 1
                test_flow_steps.append({"step": '1. Tap Overview -> verify Overview opens; go back', "status": "Planned"})
            with allure.step('2. Tap Edit Farm -> verify Edit Farm form; go back'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_100 step 2
                test_flow_steps.append({"step": '2. Tap Edit Farm -> verify Edit Farm form; go back', "status": "Planned"})
            with allure.step('3. Tap Edit Crop -> verify Edit Crop; go back'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_100 step 3
                test_flow_steps.append({"step": '3. Tap Edit Crop -> verify Edit Crop; go back', "status": "Planned"})
            with allure.step('4. Tap Edit Boundary -> verify boundary editor'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_100 step 4
                test_flow_steps.append({"step": '4. Tap Edit Boundary -> verify boundary editor', "status": "Planned"})
            with allure.step('Verify expected result: Each option opens its corresponding screen prefilled with the selected farm/crop context.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_100
                test_flow_steps.append({"step": 'Verify: Each option opens its corresponding screen prefilled with the selected farm/crop context.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_100_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_101 -- Successfully edit farm name and acreage')
    def test_ONBOARDPOS_TC_101(self, driver):
        """Test Type: Positive
        Preconditions: Farm exists; three-dot > Edit Farm
        Test Data: Farm Name="Test farmer Farm 1"->"Test farmer Farm 1A"; Acreage=1.5; Land Unit=Acre
        Expected Result: Success message shown; farm list reflects updated name and acreage; changes persist after refresh."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open three-dot > Edit Farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_101 step 1
                test_flow_steps.append({"step": '1. Open three-dot > Edit Farm', "status": "Planned"})
            with allure.step('2. Change Farm Name to "Test farmer Farm 1A"'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_101 step 2
                test_flow_steps.append({"step": '2. Change Farm Name to "Test farmer Farm 1A"', "status": "Planned"})
            with allure.step('3. Set Acreage to 1.5, Land Unit Acre'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_101 step 3
                test_flow_steps.append({"step": '3. Set Acreage to 1.5, Land Unit Acre', "status": "Planned"})
            with allure.step('4. Tap Update/Submit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_101 step 4
                test_flow_steps.append({"step": '4. Tap Update/Submit', "status": "Planned"})
            with allure.step('Verify expected result: Success message shown; farm list reflects updated name and acreage; changes persist after refresh.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_101
                test_flow_steps.append({"step": 'Verify: Success message shown; farm list reflects updated name and acreage; changes persist after refresh.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_101_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_102 -- Change Land Unit and verify conversion/label')
    def test_ONBOARDPOS_TC_102(self, driver):
        """Test Type: Positive
        Preconditions: Edit Farm screen open
        Test Data: Land Unit Acre -> Guntha
        Expected Result: Land Unit is saved as Guntha and displayed with the value in the farm details/overview."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open Land Unit dropdown'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_102 step 1
                test_flow_steps.append({"step": '1. Open Land Unit dropdown', "status": "Planned"})
            with allure.step('2. Select Guntha'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_102 step 2
                test_flow_steps.append({"step": '2. Select Guntha', "status": "Planned"})
            with allure.step('3. Save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_102 step 3
                test_flow_steps.append({"step": '3. Save', "status": "Planned"})
            with allure.step('Verify expected result: Land Unit is saved as Guntha and displayed with the value in the farm details/overview.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_102
                test_flow_steps.append({"step": 'Verify: Land Unit is saved as Guntha and displayed with the value in the farm details/overview.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_102_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_103 -- Edit Farm reflected in Overview and DB')
    def test_ONBOARDPOS_TC_103(self, driver):
        """Test Type: Positive
        Preconditions: DB read access; farm edited
        Test Data: Updated acreage 2.0 Acre
        Expected Result: Overview Declared Crop Area / farm area reflects 2.0 Acre; DB farm record stores the new value."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Edit acreage to 2.0 and Save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_103 step 1
                test_flow_steps.append({"step": '1. Edit acreage to 2.0 and Save', "status": "Planned"})
            with allure.step('2. Open Overview for the farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_103 step 2
                test_flow_steps.append({"step": '2. Open Overview for the farm', "status": "Planned"})
            with allure.step('3. Query farms table in DB'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_103 step 3
                test_flow_steps.append({"step": '3. Query farms table in DB', "status": "Planned"})
            with allure.step('Verify expected result: Overview Declared Crop Area / farm area reflects 2.0 Acre; DB farm record stores the new value.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_103
                test_flow_steps.append({"step": 'Verify: Overview Declared Crop Area / farm area reflects 2.0 Acre; DB farm record stores the new value.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_103_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_104 -- Mandatory Farm Name cannot be empty')
    def test_ONBOARDPOS_TC_104(self, driver):
        """Test Type: Negative
        Preconditions: Edit Farm screen open
        Test Data: Farm Name = "" (blank)
        Expected Result: Inline validation error is shown for Farm Name; the update is blocked until a value is entered."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Clear the Farm Name field'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_104 step 1
                test_flow_steps.append({"step": '1. Clear the Farm Name field', "status": "Planned"})
            with allure.step('2. Tap Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_104 step 2
                test_flow_steps.append({"step": '2. Tap Update', "status": "Planned"})
            with allure.step('Verify expected result: Inline validation error is shown for Farm Name; the update is blocked until a value is entered.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_104
                test_flow_steps.append({"step": 'Verify: Inline validation error is shown for Farm Name; the update is blocked until a value is entered.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_104_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_105 -- Invalid acreage (negative / non-numeric) rejected')
    def test_ONBOARDPOS_TC_105(self, driver):
        """Test Type: Negative
        Preconditions: Edit Farm screen open
        Test Data: Acreage = -5 ; Acreage = "abc"
        Expected Result: Negative and non-numeric acreage are rejected with a validation message; save is blocked."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Enter -5 in Acreage and try to save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_105 step 1
                test_flow_steps.append({"step": '1. Enter -5 in Acreage and try to save', "status": "Planned"})
            with allure.step('2. Enter "abc" in Acreage and try to save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_105 step 2
                test_flow_steps.append({"step": '2. Enter "abc" in Acreage and try to save', "status": "Planned"})
            with allure.step('Verify expected result: Negative and non-numeric acreage are rejected with a validation message; save is blocked.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_105
                test_flow_steps.append({"step": 'Verify: Negative and non-numeric acreage are rejected with a validation message; save is blocked.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_105_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_106 -- Farm Name exceeding maximum length is restricted')
    def test_ONBOARDPOS_TC_106(self, driver):
        """Test Type: Negative
        Preconditions: Edit Farm screen open
        Test Data: Farm Name = 256 characters
        Expected Result: Input is truncated to the allowed maximum or a max-length validation error is shown; no crash/overflow."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Paste a 256-character string into Farm Name'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_106 step 1
                test_flow_steps.append({"step": '1. Paste a 256-character string into Farm Name', "status": "Planned"})
            with allure.step('2. Attempt to save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_106 step 2
                test_flow_steps.append({"step": '2. Attempt to save', "status": "Planned"})
            with allure.step('Verify expected result: Input is truncated to the allowed maximum or a max-length validation error is shown; no crash/overflow.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_106
                test_flow_steps.append({"step": 'Verify: Input is truncated to the allowed maximum or a max-length validation error is shown; no crash/overflow.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_106_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_107 -- Special characters / emoji in Farm Name handled')
    def test_ONBOARDPOS_TC_107(self, driver):
        """Test Type: Negative
        Preconditions: Edit Farm screen open
        Test Data: Farm Name = "Farm <#@!>??"
        Expected Result: Either the value is accepted and stored/rendered correctly, or invalid characters are blocked with a clear message; no data corruption."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Enter special characters and an emoji in Farm Name'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_107 step 1
                test_flow_steps.append({"step": '1. Enter special characters and an emoji in Farm Name', "status": "Planned"})
            with allure.step('2. Save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_107 step 2
                test_flow_steps.append({"step": '2. Save', "status": "Planned"})
            with allure.step('Verify expected result: Either the value is accepted and stored/rendered correctly, or invalid characters are blocked with a clear message; no data corruption.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_107
                test_flow_steps.append({"step": 'Verify: Either the value is accepted and stored/rendered correctly, or invalid characters are blocked with a clear message; no data corruption.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_107_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_108 -- Cancel discards Edit Farm changes')
    def test_ONBOARDPOS_TC_108(self, driver):
        """Test Type: Negative
        Preconditions: Edit Farm screen open
        Test Data: Change name then Cancel
        Expected Result: No changes are saved; the farm retains its original values."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Change the Farm Name'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_108 step 1
                test_flow_steps.append({"step": '1. Change the Farm Name', "status": "Planned"})
            with allure.step('2. Tap Cancel'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_108 step 2
                test_flow_steps.append({"step": '2. Tap Cancel', "status": "Planned"})
            with allure.step('Verify expected result: No changes are saved; the farm retains its original values.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_108
                test_flow_steps.append({"step": 'Verify: No changes are saved; the farm retains its original values.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_108_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farm')
    @allure.title('ONBOARDPOS_TC_109 -- Delete a farm via confirmation (Yes)')
    def test_ONBOARDPOS_TC_109(self, driver):
        """Test Type: Positive
        Preconditions: Farm exists; three-dot > Delete Farm
        Test Data: Farm: Testing Farm 2
        Expected Result: Farm is removed from the list; success feedback shown; count decreases; farm no longer returned after refresh."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open three-dot > Delete Farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_109 step 1
                test_flow_steps.append({"step": '1. Open three-dot > Delete Farm', "status": "Planned"})
            with allure.step('2. On the confirmation ("Are you sure you want to delete this farm?") tap Yes/Delete'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_109 step 2
                test_flow_steps.append({"step": '2. On the confirmation ("Are you sure you want to delete this farm?") tap Yes/Delete', "status": "Planned"})
            with allure.step('Verify expected result: Farm is removed from the list; success feedback shown; count decreases; farm no longer returned after refresh.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_109
                test_flow_steps.append({"step": 'Verify: Farm is removed from the list; success feedback shown; count decreases; farm no longer returned after refresh.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_109_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_109 (Variant 2) -- Delete a farm via confirmation (Yes)')
    def test_ONBOARDPOS_TC_109_dup2(self, driver):
        """Test Type: Positive
        Preconditions: Farm exists; three-dot > Delete Farm
        Test Data: Farm: Testing Farm 2
        Expected Result: Active farmer farms toast will be get as "oops! Request Farm has some active crops!"""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open three-dot > Delete Farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_109 step 1
                test_flow_steps.append({"step": '1. Open three-dot > Delete Farm', "status": "Planned"})
            with allure.step('2. On the confirmation ("Are you sure you want to delete this farm?") tap Yes/Delete'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_109 step 2
                test_flow_steps.append({"step": '2. On the confirmation ("Are you sure you want to delete this farm?") tap Yes/Delete', "status": "Planned"})
            with allure.step('Verify expected result: Active farmer farms toast will be get as "oops! Request Farm has some active crops!'):
                # TODO: Implement assertion for ONBOARDPOS_TC_109
                test_flow_steps.append({"step": 'Verify: Active farmer farms toast will be get as "oops! Request Farm has some active crops!', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_109_dup2_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_112 -- Cancel on delete confirmation keeps the farm')
    def test_ONBOARDPOS_TC_112(self, driver):
        """Test Type: Negative
        Preconditions: Delete confirmation dialog open
        Test Data: Farm: Testing Farm 2
        Expected Result: Dialog closes; the farm is NOT deleted and remains in the list unchanged."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open Delete Farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_112 step 1
                test_flow_steps.append({"step": '1. Open Delete Farm', "status": "Planned"})
            with allure.step('2. On confirmation tap Cancel'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_112 step 2
                test_flow_steps.append({"step": '2. On confirmation tap Cancel', "status": "Planned"})
            with allure.step('Verify expected result: Dialog closes; the farm is NOT deleted and remains in the list unchanged.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_112
                test_flow_steps.append({"step": 'Verify: Dialog closes; the farm is NOT deleted and remains in the list unchanged.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_112_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Crop')
    @allure.title('ONBOARDPOS_TC_114 -- Delete crop keeps the farm and boundary intact')
    def test_ONBOARDPOS_TC_114(self, driver):
        """Test Type: Positive
        Preconditions: Farm has crop and boundary
        Test Data: Farm with crop + boundary
        Expected Result: Only the crop is removed; farm and boundary are preserved."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('"1. Open three-dot > Delete Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_114 step 1
                test_flow_steps.append({"step": '"1. Open three-dot > Delete Crop', "status": "Planned"})
            with allure.step('2. On the confirmation (""Are you sure you want to delete this crop?"") tap Yes/Delete"3. Delete the crop and confirm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_114 step 2
                test_flow_steps.append({"step": '2. On the confirmation (""Are you sure you want to delete this crop?"") tap Yes/Delete"3. Delete the crop and confirm', "status": "Planned"})
            with allure.step('4. Check the farm still exists with its boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_114 step 3
                test_flow_steps.append({"step": '4. Check the farm still exists with its boundary', "status": "Planned"})
            with allure.step('Verify expected result: Only the crop is removed; farm and boundary are preserved.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_114
                test_flow_steps.append({"step": 'Verify: Only the crop is removed; farm and boundary are preserved.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_114_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_116 -- Cancel on delete-crop confirmation keeps the crop')
    def test_ONBOARDPOS_TC_116(self, driver):
        """Test Type: Negative
        Preconditions: Delete Crop confirmation open
        Test Data: Crop: Apple Ber
        Expected Result: Crop is not deleted and remains associated with the farm."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. "Open three-dotOpen Delete Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_116 step 1
                test_flow_steps.append({"step": '1. "Open three-dotOpen Delete Crop', "status": "Planned"})
            with allure.step('2. Tap Cancel'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_116 step 2
                test_flow_steps.append({"step": '2. Tap Cancel', "status": "Planned"})
            with allure.step('Verify expected result: Crop is not deleted and remains associated with the farm.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_116
                test_flow_steps.append({"step": 'Verify: Crop is not deleted and remains associated with the farm.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_116_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Edit Crop')
    @allure.title('ONBOARDPOS_TC_117 -- Edit crop from Active farm (change crop name)')
    def test_ONBOARDPOS_TC_117(self, driver):
        """Test Type: Positive
        Preconditions: Active farm has a crop; three-dot > Edit Crop
        Test Data: Crop Apple Ber -> Sweet Orange
        Expected Result: Crop is updated; new crop name and fields persist; Overview reflects the change."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open Edit Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_117 step 1
                test_flow_steps.append({"step": '1. Open Edit Crop', "status": "Planned"})
            with allure.step('2. Change Crop Name to Sweet Orange'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_117 step 2
                test_flow_steps.append({"step": '2. Change Crop Name to Sweet Orange', "status": "Planned"})
            with allure.step('3. Adjust dates as needed'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_117 step 3
                test_flow_steps.append({"step": '3. Adjust dates as needed', "status": "Planned"})
            with allure.step('4. Tap Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_117 step 4
                test_flow_steps.append({"step": '4. Tap Update', "status": "Planned"})
            with allure.step('Verify expected result: Crop is updated; new crop name and fields persist; Overview reflects the change.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_117
                test_flow_steps.append({"step": 'Verify: Crop is updated; new crop name and fields persist; Overview reflects the change.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_117_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_118 -- Edit crop from Pending farm (three-dot menu)')
    def test_ONBOARDPOS_TC_118(self, driver):
        """Test Type: Positive
        Preconditions: Pending farm has a crop
        Test Data: Pending farm crop edit
        Expected Result: Crop edit is saved for the pending farm and reflected in its record."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Go to Pending list / farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_118 step 1
                test_flow_steps.append({"step": '1. Go to Pending list / farm', "status": "Planned"})
            with allure.step('2. Open three-dot > Edit Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_118 step 2
                test_flow_steps.append({"step": '2. Open three-dot > Edit Crop', "status": "Planned"})
            with allure.step('3. Modify a field'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_118 step 3
                test_flow_steps.append({"step": '3. Modify a field', "status": "Planned"})
            with allure.step('4. Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_118 step 4
                test_flow_steps.append({"step": '4. Update', "status": "Planned"})
            with allure.step('Verify expected result: Crop edit is saved for the pending farm and reflected in its record.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_118
                test_flow_steps.append({"step": 'Verify: Crop edit is saved for the pending farm and reflected in its record.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_118_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_119 -- Edit inter-crop duration and dates')
    def test_ONBOARDPOS_TC_119(self, driver):
        """Test Type: Positive
        Preconditions: Crop with inter-crop; Edit Crop open
        Test Data: Inter-Crop Bengal Gram; Duration Short->Medium (100 Days)
        Expected Result: Inter-crop changes are saved and reflected."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open Edit Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_119 step 1
                test_flow_steps.append({"step": '1. Open Edit Crop', "status": "Planned"})
            with allure.step('2. Change Inter-Crop Duration to Medium (100 Days)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_119 step 2
                test_flow_steps.append({"step": '2. Change Inter-Crop Duration to Medium (100 Days)', "status": "Planned"})
            with allure.step('3. Update Inter-Crop Est. Harvest Date'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_119 step 3
                test_flow_steps.append({"step": '3. Update Inter-Crop Est. Harvest Date', "status": "Planned"})
            with allure.step('4. Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_119 step 4
                test_flow_steps.append({"step": '4. Update', "status": "Planned"})
            with allure.step('Verify expected result: Inter-crop changes are saved and reflected.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_119
                test_flow_steps.append({"step": 'Verify: Inter-crop changes are saved and reflected.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_119_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_121 -- Crop Name is mandatory")
    def test_ONBOARDPOS_TC_121(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Leave Crop Name as \"Select Crop Name\""):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_121 step 1
                test_flow_steps.append({"step": "1. Leave Crop Name as \"Select Crop Name\"", "status": "Planned"})
            with allure.step("2. Tap Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_121 step 2
                test_flow_steps.append({"step": "2. Tap Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_121_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_122 -- Crop Duration mandatory for seasonal crop")
    def test_ONBOARDPOS_TC_122(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select Crop Name=Cotton"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_122 step 1
                test_flow_steps.append({"step": "1. Select Crop Name=Cotton", "status": "Planned"})
            with allure.step("2. Leave Crop Duration unselected"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_122 step 2
                test_flow_steps.append({"step": "2. Leave Crop Duration unselected", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_122 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_122_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_123 -- Sowing Type mandatory for seasonal crop")
    def test_ONBOARDPOS_TC_123(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select crop and duration"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_123 step 1
                test_flow_steps.append({"step": "1. Select crop and duration", "status": "Planned"})
            with allure.step("2. Leave Sowing Type unselected"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_123 step 2
                test_flow_steps.append({"step": "2. Leave Sowing Type unselected", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_123 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_123_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_124 -- Plantation Date mandatory for perennial crop")
    def test_ONBOARDPOS_TC_124(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select Crop Name=Oil Palm"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_124 step 1
                test_flow_steps.append({"step": "1. Select Crop Name=Oil Palm", "status": "Planned"})
            with allure.step("2. Leave Plantation Date empty"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_124 step 2
                test_flow_steps.append({"step": "2. Leave Plantation Date empty", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_124 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_124_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_125 -- R Cycle mandatory when Sugarcane Ratoon Crop selected")
    def test_ONBOARDPOS_TC_125(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select Sugarcane and Sowing Type=Ratoon Crop"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_125 step 1
                test_flow_steps.append({"step": "1. Select Sugarcane and Sowing Type=Ratoon Crop", "status": "Planned"})
            with allure.step("2. Leave R Cycle unselected"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_125 step 2
                test_flow_steps.append({"step": "2. Leave R Cycle unselected", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_125 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_125_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_126 -- Empty Sowing/Harvest dates blocked when required")
    def test_ONBOARDPOS_TC_126(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Fill crop, duration, sowing type"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_126 step 1
                test_flow_steps.append({"step": "1. Fill crop, duration, sowing type", "status": "Planned"})
            with allure.step("2. Leave Sowing Date and Est. Harvest Date empty"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_126 step 2
                test_flow_steps.append({"step": "2. Leave Sowing Date and Est. Harvest Date empty", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_126 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_126_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_128 -- Previous Harvest Date in the future rejected (Ratoon)")
    def test_ONBOARDPOS_TC_128(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select Sugarcane Ratoon, R Cycle=R1"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_128 step 1
                test_flow_steps.append({"step": "1. Select Sugarcane Ratoon, R Cycle=R1", "status": "Planned"})
            with allure.step("2. Set Previous Harvest Date to a future date"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_128 step 2
                test_flow_steps.append({"step": "2. Set Previous Harvest Date to a future date", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_128 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_128_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_129 -- Invalid/malformed date input handled")
    def test_ONBOARDPOS_TC_129(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Attempt to enter an invalid date 32/13/2026"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_129 step 1
                test_flow_steps.append({"step": "1. Attempt to enter an invalid date 32/13/2026", "status": "Planned"})
            with allure.step("2. Observe behaviour"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_129 step 2
                test_flow_steps.append({"step": "2. Observe behaviour", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_129_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_130 -- Future-dated Sowing Date boundary behaviour")
    def test_ONBOARDPOS_TC_130(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Set Sowing Date to 01/01/2030"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_130 step 1
                test_flow_steps.append({"step": "1. Set Sowing Date to 01/01/2030", "status": "Planned"})
            with allure.step("2. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_130 step 2
                test_flow_steps.append({"step": "2. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_130_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Boundary')
    @allure.title('ONBOARDPOS_TC_131 -- Edit an existing drawn boundary and re-save')
    def test_ONBOARDPOS_TC_131(self, driver):
        """Test Type: Positive
        Preconditions: Farm has a drawn boundary; three-dot > Edit Boundary
        Test Data: Existing polygon adjusted; new area recalculated
        Expected Result: Boundary editor loads the existing polygon; edits recalculate the area; the updated boundary is saved."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open three-dot > Edit Boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_131 step 1
                test_flow_steps.append({"step": '1. Open three-dot > Edit Boundary', "status": "Planned"})
            with allure.step('2. Drag a vertex / add/remove a point'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_131 step 2
                test_flow_steps.append({"step": '2. Drag a vertex / add/remove a point', "status": "Planned"})
            with allure.step('3. Observe recalculated area'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_131 step 3
                test_flow_steps.append({"step": '3. Observe recalculated area', "status": "Planned"})
            with allure.step('4. Save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_131 step 4
                test_flow_steps.append({"step": '4. Save', "status": "Planned"})
            with allure.step('Verify expected result: Boundary editor loads the existing polygon; edits recalculate the area; the updated boundary is saved.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_131
                test_flow_steps.append({"step": 'Verify: Boundary editor loads the existing polygon; edits recalculate the area; the updated boundary is saved.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_131_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_132 -- Cancel Edit Boundary keeps original polygon')
    def test_ONBOARDPOS_TC_132(self, driver):
        """Test Type: Positive
        Preconditions: Edit Boundary open
        Test Data: Edit then Cancel
        Expected Result: Original boundary and area are retained unchanged."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Modify the polygon'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_132 step 1
                test_flow_steps.append({"step": '1. Modify the polygon', "status": "Planned"})
            with allure.step('2. Cancel/back without saving'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_132 step 2
                test_flow_steps.append({"step": '2. Cancel/back without saving', "status": "Planned"})
            with allure.step('Verify expected result: Original boundary and area are retained unchanged.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_132
                test_flow_steps.append({"step": 'Verify: Original boundary and area are retained unchanged.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_132_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Farmer Workflow')
    @allure.title('ONBOARDPOS_TC_134 -- Select pending farmer and add farm, crop and boundary')
    def test_ONBOARDPOS_TC_134(self, driver):
        """Test Type: Positive
        Preconditions: Pending tab open
        Test Data: Pending farmer T A NoFarm
        Expected Result: The pending farmer is progressed through farm, boundary and crop; once complete the farmer moves to Active."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. tab on  pending farmer'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_134 step 1
                test_flow_steps.append({"step": '1. tab on  pending farmer', "status": "Planned"})
            with allure.step('2. select the any farmer'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_134 step 2
                test_flow_steps.append({"step": '2. select the any farmer', "status": "Planned"})
            with allure.step('3. click on add farm determine the bounary 3 options(draw on map,walk and select & offline bounary capture)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_134 step 3
                test_flow_steps.append({"step": '3. click on add farm determine the bounary 3 options(draw on map,walk and select & offline bounary capture)', "status": "Planned"})
            with allure.step('4. select draw on map , add farm,add crop,add boundary save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_134 step 4
                test_flow_steps.append({"step": '4. select draw on map , add farm,add crop,add boundary save', "status": "Planned"})
            with allure.step('Verify expected result: The pending farmer is progressed through farm, boundary and crop; once complete the farmer moves to Active.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_134
                test_flow_steps.append({"step": 'Verify: The pending farmer is progressed through farm, boundary and crop; once complete the farmer moves to Active.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_134_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_135 -- Add Crop for pending farm via three-dot')
    def test_ONBOARDPOS_TC_135(self, driver):
        """Test Type: Positive
        Preconditions: Pending farm exists
        Test Data: Pending farm three-dot
        Expected Result: Crop is added to the pending farm and its record updates."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. hamburger Open the pending farm three-dot'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_135 step 1
                test_flow_steps.append({"step": '1. hamburger Open the pending farm three-dot', "status": "Planned"})
            with allure.step('2. Tap Add Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_135 step 2
                test_flow_steps.append({"step": '2. Tap Add Crop', "status": "Planned"})
            with allure.step('3. Complete and Submit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_135 step 3
                test_flow_steps.append({"step": '3. Complete and Submit', "status": "Planned"})
            with allure.step('Verify expected result: Crop is added to the pending farm and its record updates.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_135
                test_flow_steps.append({"step": 'Verify: Crop is added to the pending farm and its record updates.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_135_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Business Unit Change')
    @allure.title('ONBOARDPOS_TC_136 -- Changing Business Unit refreshes Role in Pending flow')
    def test_ONBOARDPOS_TC_136(self, driver):
        """Test Type: Positive
        Preconditions: Pending farmer add/edit with BU & Role
        Test Data: BU TestTeam -> testing (26)
        Expected Result: On Business Unit change the Role/Field Agent resets and reloads roles for the new Business Unit (REQ-06/07 alignment)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. In the pending farmer flow select a Business Unit and a Role'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_136 step 1
                test_flow_steps.append({"step": '1. In the pending farmer flow select a Business Unit and a Role', "status": "Planned"})
            with allure.step('2. Change the Business Unit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_136 step 2
                test_flow_steps.append({"step": '2. Change the Business Unit', "status": "Planned"})
            with allure.step('3. Observe the Role field'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_136 step 3
                test_flow_steps.append({"step": '3. Observe the Role field', "status": "Planned"})
            with allure.step('Verify expected result: On Business Unit change the Role/Field Agent resets and reloads roles for the new Business Unit (REQ-06/07 alignment).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_136
                test_flow_steps.append({"step": 'Verify: On Business Unit change the Role/Field Agent resets and reloads roles for the new Business Unit (REQ-06/07 alignment).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_136_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_137 -- Role cannot be submitted from a stale Business Unit')
    def test_ONBOARDPOS_TC_137(self, driver):
        """Test Type: Negative
        Preconditions: Pending flow
        Test Data: Change BU after selecting Role, then submit
        Expected Result: Submission is blocked or forces reselection of a Role valid for BU-B; no mismatched BU/Role record is created."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select Role under BU-A'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_137 step 1
                test_flow_steps.append({"step": '1. Select Role under BU-A', "status": "Planned"})
            with allure.step('2. Change to BU-B without reselecting Role'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_137 step 2
                test_flow_steps.append({"step": '2. Change to BU-B without reselecting Role', "status": "Planned"})
            with allure.step('3. Submit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_137 step 3
                test_flow_steps.append({"step": '3. Submit', "status": "Planned"})
            with allure.step('Verify expected result: Submission is blocked or forces reselection of a Role valid for BU-B; no mismatched BU/Role record is created.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_137
                test_flow_steps.append({"step": 'Verify: Submission is blocked or forces reselection of a Role valid for BU-B; no mismatched BU/Role record is created.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_137_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Move to New Season')
    @allure.title('ONBOARDPOS_TC_138 -- Verify that a historical farmer can be moved to a new season by adding a crop to an existing farm')
    def test_ONBOARDPOS_TC_138(self, driver):
        """Test Type: Positive
        Preconditions: A farmer exists in the Historical Farmer list with at least one existing farm
        Test Data: Historical farmer mobile number; existing farm
        Expected Result: The selected historical farmer's existing farm is displayed, and the new crop is added successfully. The farmer is moved to the new season according to the application workflow."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Click Add.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_138 step 1
                test_flow_steps.append({"step": '1. Click Add.', "status": "Planned"})
            with allure.step('2. Select Add Existing Farmer.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_138 step 2
                test_flow_steps.append({"step": '2. Select Add Existing Farmer.', "status": "Planned"})
            with allure.step('3. Search using the mobile number of a farmer in the Historical Farmer list.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_138 step 3
                test_flow_steps.append({"step": '3. Search using the mobile number of a farmer in the Historical Farmer list.', "status": "Planned"})
            with allure.step('4. Select View Existing Farms.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_138 step 4
                test_flow_steps.append({"step": '4. Select View Existing Farms.', "status": "Planned"})
            with allure.step('5. Select the required existing farm.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_138 step 5
                test_flow_steps.append({"step": '5. Select the required existing farm.', "status": "Planned"})
            with allure.step('6. Add the crop details and click Submit.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_138 step 6
                test_flow_steps.append({"step": '6. Add the crop details and click Submit.', "status": "Planned"})
            with allure.step('7. Verify the farmer and crop details after submission.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_138 step 7
                test_flow_steps.append({"step": '7. Verify the farmer and crop details after submission.', "status": "Planned"})
            with allure.step("Verify expected result: The selected historical farmer's existing farm is displayed, and the new crop is added successfully. The farmer is moved to the new season according to the application workflow."):
                # TODO: Implement assertion for ONBOARDPOS_TC_138
                test_flow_steps.append({"step": "Verify: The selected historical farmer's existing farm is displayed, and the new crop is added successfully. The farmer is moved to the new season according to the application workflow.", "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_138_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Overview')
    @allure.title('ONBOARDPOS_TC_139 -- Overview for farm + crop + boundary shows all sections')
    def test_ONBOARDPOS_TC_139(self, driver):
        """Test Type: Positive
        Preconditions: Farm has crop and boundary
        Test Data: Crop=Oil Palm Perennial; Captured Area 10.49 acre
        Expected Result: Overview shows Crop Performance (Status), Crop Details (Crop ID, Crop Type, Year, Crop Name, Declared vs Captured Area, Observed Deviation, Sowing Type, Plantation/Harvest dates, Plant Age), plus Farmer, Farm and Organisation details."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open three-dot > Overview for a farm with crop and boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_139 step 1
                test_flow_steps.append({"step": '1. Open three-dot > Overview for a farm with crop and boundary', "status": "Planned"})
            with allure.step('2. Expand Crop Details, Farmer Details, Farm Details, Organisation Details'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_139 step 2
                test_flow_steps.append({"step": '2. Expand Crop Details, Farmer Details, Farm Details, Organisation Details', "status": "Planned"})
            with allure.step('Verify expected result: Overview shows Crop Performance (Status), Crop Details (Crop ID, Crop Type, Year, Crop Name, Declared vs Captured Area, Observed Deviation, Sowing Type, Plantation/Harvest dates, Plant Age), plus Farmer, Farm and Organisation details.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_139
                test_flow_steps.append({"step": 'Verify: Overview shows Crop Performance (Status), Crop Details (Crop ID, Crop Type, Year, Crop Name, Declared vs Captured Area, Observed Deviation, Sowing Type, Plantation/Harvest dates, Plant Age), plus Farmer, Farm and Organisation details.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_139_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_140 -- Overview for farm only (no crop/boundary)')
    def test_ONBOARDPOS_TC_140(self, driver):
        """Test Type: Positive
        Preconditions: Farm has neither crop nor boundary
        Test Data: Farm without crop or boundary
        Expected Result: Overview renders farm and organisation details; crop performance shows empty/placeholder values (0 area / status -) without errors."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. pending farms - three dots - Open Overview for a farm-only record'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_140 step 1
                test_flow_steps.append({"step": '1. pending farms - three dots - Open Overview for a farm-only record', "status": "Planned"})
            with allure.step('2. Observe the sections'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_140 step 2
                test_flow_steps.append({"step": '2. Observe the sections', "status": "Planned"})
            with allure.step('Verify expected result: Overview renders farm and organisation details; crop performance shows empty/placeholder values (0 area / status -) without errors.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_140
                test_flow_steps.append({"step": 'Verify: Overview renders farm and organisation details; crop performance shows empty/placeholder values (0 area / status -) without errors.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_140_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_141 -- Overview for farm + boundary (no crop)')
    def test_ONBOARDPOS_TC_141(self, driver):
        """Test Type: Positive
        Preconditions: Farm has boundary but no crop
        Test Data: Captured Area present; Declared 0
        Expected Result: Captured Area shows the boundary area; Declared Crop Area shows 0 with the corresponding Observed Deviation; no crash."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Pending farms - three dots Open Overview'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_141 step 1
                test_flow_steps.append({"step": '1. Pending farms - three dots Open Overview', "status": "Planned"})
            with allure.step('2. Check Captured Area vs Declared Crop Area'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_141 step 2
                test_flow_steps.append({"step": '2. Check Captured Area vs Declared Crop Area', "status": "Planned"})
            with allure.step('Verify expected result: Captured Area shows the boundary area; Declared Crop Area shows 0 with the corresponding Observed Deviation; no crash.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_141
                test_flow_steps.append({"step": 'Verify: Captured Area shows the boundary area; Declared Crop Area shows 0 with the corresponding Observed Deviation; no crash.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_141_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_143 -- Overview Farm Details show farm location fields')
    def test_ONBOARDPOS_TC_143(self, driver):
        """Test Type: Positive
        Preconditions: Farm Overview open
        Test Data: Village Jaggaram; Mandal Dammapeta; District Bhadradri Kothagudem; State Telangana; Acreage 4.57
        Expected Result: Village, Mandal, District, State, Acreage and Business Unit/Field Agent are displayed correctly."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Expand Farm Details in Overview'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_143 step 1
                test_flow_steps.append({"step": '1. Expand Farm Details in Overview', "status": "Planned"})
            with allure.step('Verify expected result: Village, Mandal, District, State, Acreage and Business Unit/Field Agent are displayed correctly.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_143
                test_flow_steps.append({"step": 'Verify: Village, Mandal, District, State, Acreage and Business Unit/Field Agent are displayed correctly.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_143_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Dashboard')
    @allure.title('ONBOARDPOS_TC_145 -- Open Dashboard tab and view summary widgets (Inferred)')
    def test_ONBOARDPOS_TC_145(self, driver):
        """Test Type: Positive
        Preconditions: Logged in
        Test Data: Role: Administrator
        Expected Result: (Inferred) Dashboard loads with summary metrics such as Farmer Count, Acreage and Crop Count and the Add action."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Dashboard in bottom nav'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_145 step 1
                test_flow_steps.append({"step": '1. Tap Dashboard in bottom nav', "status": "Planned"})
            with allure.step('2. Observe summary widgets'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_145 step 2
                test_flow_steps.append({"step": '2. Observe summary widgets', "status": "Planned"})
            with allure.step('Verify expected result: (Inferred) Dashboard loads with summary metrics such as Farmer Count, Acreage and Crop Count and the Add action.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_145
                test_flow_steps.append({"step": 'Verify: (Inferred) Dashboard loads with summary metrics such as Farmer Count, Acreage and Crop Count and the Add action.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_145_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_146 -- Dashboard filters: Business Unit, Location, Role, Crop (Inferred)')
    def test_ONBOARDPOS_TC_146(self, driver):
        """Test Type: Positive
        Preconditions: Dashboard open
        Test Data: BU/Location/Role/Crop
        Expected Result: (Inferred) Dashboard metrics recalculate for the selected filters."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply Business Unit filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_146 step 1
                test_flow_steps.append({"step": '1. Apply Business Unit filter', "status": "Planned"})
            with allure.step('2. Apply Location, Role and Crop filters'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_146 step 2
                test_flow_steps.append({"step": '2. Apply Location, Role and Crop filters', "status": "Planned"})
            with allure.step('3. Observe metrics'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_146 step 3
                test_flow_steps.append({"step": '3. Observe metrics', "status": "Planned"})
            with allure.step('Verify expected result: (Inferred) Dashboard metrics recalculate for the selected filters.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_146
                test_flow_steps.append({"step": 'Verify: (Inferred) Dashboard metrics recalculate for the selected filters.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_146_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_147 -- Changing Business Unit refreshes Location, Role, Crop (Inferred)')
    def test_ONBOARDPOS_TC_147(self, driver):
        """Test Type: Positive
        Preconditions: Dashboard filters set
        Test Data: BU change
        Expected Result: (Inferred) Location, Role and Crop reset and reload for the new Business Unit, mirroring the Farmer-list cascade."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Set Location/Role/Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_147 step 1
                test_flow_steps.append({"step": '1. Set Location/Role/Crop', "status": "Planned"})
            with allure.step('2. Change Business Unit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_147 step 2
                test_flow_steps.append({"step": '2. Change Business Unit', "status": "Planned"})
            with allure.step('3. Observe dependent filters'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_147 step 3
                test_flow_steps.append({"step": '3. Observe dependent filters', "status": "Planned"})
            with allure.step('Verify expected result: (Inferred) Location, Role and Crop reset and reload for the new Business Unit, mirroring the Farmer-list cascade.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_147
                test_flow_steps.append({"step": 'Verify: (Inferred) Location, Role and Crop reset and reload for the new Business Unit, mirroring the Farmer-list cascade.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_147_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_148 -- Changing Location refreshes Role and Crop (Inferred)')
    def test_ONBOARDPOS_TC_148(self, driver):
        """Test Type: Positive
        Preconditions: Dashboard filters set
        Test Data: Location change
        Expected Result: (Inferred) Role and Crop reset and reload for the new Location."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Change Location'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_148 step 1
                test_flow_steps.append({"step": '1. Change Location', "status": "Planned"})
            with allure.step('2. Observe Role and Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_148 step 2
                test_flow_steps.append({"step": '2. Observe Role and Crop', "status": "Planned"})
            with allure.step('Verify expected result: (Inferred) Role and Crop reset and reload for the new Location.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_148
                test_flow_steps.append({"step": 'Verify: (Inferred) Role and Crop reset and reload for the new Location.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_148_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_149 -- Changing Role refreshes Crop (Inferred)')
    def test_ONBOARDPOS_TC_149(self, driver):
        """Test Type: Positive
        Preconditions: Dashboard filters set
        Test Data: Role change
        Expected Result: (Inferred) Crop resets and reloads for the new Role."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Change Role'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_149 step 1
                test_flow_steps.append({"step": '1. Change Role', "status": "Planned"})
            with allure.step('2. Observe Crop filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_149 step 2
                test_flow_steps.append({"step": '2. Observe Crop filter', "status": "Planned"})
            with allure.step('Verify expected result: (Inferred) Crop resets and reloads for the new Role.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_149
                test_flow_steps.append({"step": 'Verify: (Inferred) Crop resets and reloads for the new Role.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_149_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_150 -- Dashboard counts match Farmer/Crop lists and DB (Inferred)')
    def test_ONBOARDPOS_TC_150(self, driver):
        """Test Type: Positive
        Preconditions: Dashboard + DB access
        Test Data: Farmer Count / Acreage / Crop Count
        Expected Result: (Inferred) Dashboard aggregates match the underlying list counts and DB totals for the same filters."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Note Farmer Count, Acreage, Crop Count on Dashboard'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_150 step 1
                test_flow_steps.append({"step": '1. Note Farmer Count, Acreage, Crop Count on Dashboard', "status": "Planned"})
            with allure.step('2. Cross-check against Farmer/Crops lists and DB aggregates'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_150 step 2
                test_flow_steps.append({"step": '2. Cross-check against Farmer/Crops lists and DB aggregates', "status": "Planned"})
            with allure.step('Verify expected result: (Inferred) Dashboard aggregates match the underlying list counts and DB totals for the same filters.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_150
                test_flow_steps.append({"step": 'Verify: (Inferred) Dashboard aggregates match the underlying list counts and DB totals for the same filters.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_150_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crops Tab')
    @allure.title('ONBOARDPOS_TC_154 -- Open Crops tab and view crop list')
    def test_ONBOARDPOS_TC_154(self, driver):
        """Test Type: Positive
        Preconditions: Logged in
        Test Data: Total Records e.g. 20/41
        Expected Result: A searchable master crop list is shown (Amla, Apple Ber, Areca Nut, ATGC Cotton variants, Banana, ...) with a records counter."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Crops in bottom nav'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_154 step 1
                test_flow_steps.append({"step": '1. Tap Crops in bottom nav', "status": "Planned"})
            with allure.step('2. Observe the crop list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_154 step 2
                test_flow_steps.append({"step": '2. Observe the crop list', "status": "Planned"})
            with allure.step('Verify expected result: A searchable master crop list is shown (Amla, Apple Ber, Areca Nut, ATGC Cotton variants, Banana, ...) with a records counter.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_154
                test_flow_steps.append({"step": 'Verify: A searchable master crop list is shown (Amla, Apple Ber, Areca Nut, ATGC Cotton variants, Banana, ...) with a records counter.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_154_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_155 -- Search a crop in the list')
    def test_ONBOARDPOS_TC_155(self, driver):
        """Test Type: Positive
        Preconditions: Crops tab open
        Test Data: Search = "Cotton"
        Expected Result: Only crops matching Cotton are listed."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Type Cotton in the search box'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_155 step 1
                test_flow_steps.append({"step": '1. Type Cotton in the search box', "status": "Planned"})
            with allure.step('2. Observe the filtered crops'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_155 step 2
                test_flow_steps.append({"step": '2. Observe the filtered crops', "status": "Planned"})
            with allure.step('Verify expected result: Only crops matching Cotton are listed.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_155
                test_flow_steps.append({"step": 'Verify: Only crops matching Cotton are listed.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_155_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_157 -- Empty crop search shows no results state')
    def test_ONBOARDPOS_TC_157(self, driver):
        """Test Type: Negative
        Preconditions: Crops tab open
        Test Data: Search = "Xyz"
        Expected Result: A no-results/empty state is shown."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Search a non-existent crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_157 step 1
                test_flow_steps.append({"step": '1. Search a non-existent crop', "status": "Planned"})
            with allure.step('2. Observe'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_157 step 2
                test_flow_steps.append({"step": '2. Observe', "status": "Planned"})
            with allure.step('Verify expected result: A no-results/empty state is shown.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_157
                test_flow_steps.append({"step": 'Verify: A no-results/empty state is shown.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_157_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_156 -- Farm Type filter (All/Only farms/No Crops/No Boundary)')
    def test_ONBOARDPOS_TC_156(self, driver):
        """Test Type: Positive
        Preconditions: Crops/farms list open
        Test Data: Select The Farm Type
        Expected Result: The list filters to farms with no crops, then to farms with no boundary; an Active/Historical toggle is also available."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. hamburger > profile setting > tab on Pending farms > Open the Farm Type filter'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_156 step 1
                test_flow_steps.append({"step": '1. hamburger > profile setting > tab on Pending farms > Open the Farm Type filter', "status": "Planned"})
            with allure.step('2. Select "Farms With No Crops"'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_156 step 2
                test_flow_steps.append({"step": '2. Select "Farms With No Crops"', "status": "Planned"})
            with allure.step('3. Then "Farms With No Boundary"'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_156 step 3
                test_flow_steps.append({"step": '3. Then "Farms With No Boundary"', "status": "Planned"})
            with allure.step('Verify expected result: The list filters to farms with no crops, then to farms with no boundary; an Active/Historical toggle is also available.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_156
                test_flow_steps.append({"step": 'Verify: The list filters to farms with no crops, then to farms with no boundary; an Active/Historical toggle is also available.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_156_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync - Farmer')
    @allure.title('ONBOARDPOS_TC_158 -- Add farmer offline and sync on reconnect')
    def test_ONBOARDPOS_TC_158(self, driver):
        """Test Type: Positive
        Preconditions: Boundary/master data downloaded; device offline
        Test Data: Airplane mode; Farmer=Offline Farmer 1
        Expected Result: Farmer is saved locally offline (queued); on reconnect it syncs to the server and appears in the Active list with no duplication."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Enable airplane mode'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_158 step 1
                test_flow_steps.append({"step": '1. Enable airplane mode', "status": "Planned"})
            with allure.step('2. Add a new farmer and Submit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_158 step 2
                test_flow_steps.append({"step": '2. Add a new farmer and Submit', "status": "Planned"})
            with allure.step('3. Observe local-save feedback'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_158 step 3
                test_flow_steps.append({"step": '3. Observe local-save feedback', "status": "Planned"})
            with allure.step('4. Re-enable network and let sync run'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_158 step 4
                test_flow_steps.append({"step": '4. Re-enable network and let sync run', "status": "Planned"})
            with allure.step('Verify expected result: Farmer is saved locally offline (queued); on reconnect it syncs to the server and appears in the Active list with no duplication.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_158
                test_flow_steps.append({"step": 'Verify: Farmer is saved locally offline (queued); on reconnect it syncs to the server and appears in the Active list with no duplication.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_158_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync - Farm')
    @allure.title('ONBOARDPOS_TC_159 -- Add farm offline saved locally ("Farm details saved locally")')
    def test_ONBOARDPOS_TC_159(self, driver):
        """Test Type: Positive
        Preconditions: Device offline; farmer exists
        Test Data: Offline; Farm=Farm_4055
        Expected Result: A "Farm details saved locally." confirmation appears; the farm is stored in the local queue."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Go offline'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_159 step 1
                test_flow_steps.append({"step": '1. Go offline', "status": "Planned"})
            with allure.step('2. Add a farm and Submit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_159 step 2
                test_flow_steps.append({"step": '2. Add a farm and Submit', "status": "Planned"})
            with allure.step('3. Observe the toast'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_159 step 3
                test_flow_steps.append({"step": '3. Observe the toast', "status": "Planned"})
            with allure.step('Verify expected result: A "Farm details saved locally." confirmation appears; the farm is stored in the local queue.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_159
                test_flow_steps.append({"step": 'Verify: A "Farm details saved locally." confirmation appears; the farm is stored in the local queue.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_159_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync - Boundary')
    @allure.title('ONBOARDPOS_TC_160 -- Capture boundary via Offline Boundary Capture and save')
    def test_ONBOARDPOS_TC_160(self, driver):
        """Test Type: Positive
        Preconditions: Device offline
        Test Data: Offline; points added
        Expected Result: Points are captured offline and the boundary is saved to the local queue for later sync."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open Offline Boundary Capture'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_160 step 1
                test_flow_steps.append({"step": '1. Open Offline Boundary Capture', "status": "Planned"})
            with allure.step('2. Add points around the field'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_160 step 2
                test_flow_steps.append({"step": '2. Add points around the field', "status": "Planned"})
            with allure.step('3. Save & Approve'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_160 step 3
                test_flow_steps.append({"step": '3. Save & Approve', "status": "Planned"})
            with allure.step('Verify expected result: Points are captured offline and the boundary is saved to the local queue for later sync.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_160
                test_flow_steps.append({"step": 'Verify: Points are captured offline and the boundary is saved to the local queue for later sync.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_160_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync - Crop')
    @allure.title('ONBOARDPOS_TC_161 -- Add / edit / delete crop offline and sync')
    def test_ONBOARDPOS_TC_161(self, driver):
        """Test Type: Positive
        Preconditions: Device offline; farm exists
        Test Data: Offline; Crop=Ridge Gourd
        Expected Result: All three offline crop operations queue locally and reconcile correctly with the server on reconnect (final state matches the last offline action)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Offline: Add a crop (Ridge Gourd) and Submit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_161 step 1
                test_flow_steps.append({"step": '1. Offline: Add a crop (Ridge Gourd) and Submit', "status": "Planned"})
            with allure.step('2. Offline: Edit that crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_161 step 2
                test_flow_steps.append({"step": '2. Offline: Edit that crop', "status": "Planned"})
            with allure.step('4. Reconnect and let sync complete'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_161 step 3
                test_flow_steps.append({"step": '4. Reconnect and let sync complete', "status": "Planned"})
            with allure.step('Verify expected result: All three offline crop operations queue locally and reconcile correctly with the server on reconnect (final state matches the last offline action).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_161
                test_flow_steps.append({"step": 'Verify: All three offline crop operations queue locally and reconcile correctly with the server on reconnect (final state matches the last offline action).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_161_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync')
    @allure.title('ONBOARDPOS_TC_163 -- Offline data persists across app restart before sync')
    def test_ONBOARDPOS_TC_163(self, driver):
        """Test Type: Positive
        Preconditions: Offline operations queued; still offline
        Test Data: Kill app while offline
        Expected Result: Queued offline data survives the restart and is still pending sync; nothing is lost."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Queue offline operations'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_163 step 1
                test_flow_steps.append({"step": '1. Queue offline operations', "status": "Planned"})
            with allure.step('2. Kill and relaunch the app while still offline'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_163 step 2
                test_flow_steps.append({"step": '2. Kill and relaunch the app while still offline', "status": "Planned"})
            with allure.step('3. Check the local queue'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_163 step 3
                test_flow_steps.append({"step": '3. Check the local queue', "status": "Planned"})
            with allure.step('Verify expected result: Queued offline data survives the restart and is still pending sync; nothing is lost.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_163
                test_flow_steps.append({"step": 'Verify: Queued offline data survives the restart and is still pending sync; nothing is lost.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_163_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_164 -- Sync conflict (same record edited on server) handled')
    def test_ONBOARDPOS_TC_164(self, driver):
        """Test Type: Negative
        Preconditions: Record edited offline while also changed server-side
        Test Data: Same crop edited offline and on server
        Expected Result: A conflict is detected and resolved per policy (e.g., last-write-wins or a prompt); the app does not crash and no silent data corruption occurs."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Edit a crop offline'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_164 step 1
                test_flow_steps.append({"step": '1. Edit a crop offline', "status": "Planned"})
            with allure.step('2. Have the same crop changed on the server'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_164 step 2
                test_flow_steps.append({"step": '2. Have the same crop changed on the server', "status": "Planned"})
            with allure.step('3. Reconnect and sync'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_164 step 3
                test_flow_steps.append({"step": '3. Reconnect and sync', "status": "Planned"})
            with allure.step('Verify expected result: A conflict is detected and resolved per policy (e.g., last-write-wins or a prompt); the app does not crash and no silent data corruption occurs.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_164
                test_flow_steps.append({"step": 'Verify: A conflict is detected and resolved per policy (e.g., last-write-wins or a prompt); the app does not crash and no silent data corruption occurs.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_164_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_165 -- Farmer list is viewable offline from cache')
    def test_ONBOARDPOS_TC_165(self, driver):
        """Test Type: Positive
        Preconditions: List previously loaded; device offline
        Test Data: Offline
        Expected Result: Previously cached farmers are viewable offline; an offline indicator is shown where applicable."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Load the Farmer list online'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_165 step 1
                test_flow_steps.append({"step": '1. Load the Farmer list online', "status": "Planned"})
            with allure.step('2. Go offline'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_165 step 2
                test_flow_steps.append({"step": '2. Go offline', "status": "Planned"})
            with allure.step('3. Reopen the Farmer list'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_165 step 3
                test_flow_steps.append({"step": '3. Reopen the Farmer list', "status": "Planned"})
            with allure.step('Verify expected result: Previously cached farmers are viewable offline; an offline indicator is shown where applicable.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_165
                test_flow_steps.append({"step": 'Verify: Previously cached farmers are viewable offline; an offline indicator is shown where applicable.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_165_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Navigation & Interaction')
    @allure.title('ONBOARDPOS_TC_166 -- Bottom navigation switches Dashboard/Farmer/Crops')
    def test_ONBOARDPOS_TC_166(self, driver):
        """Test Type: Positive
        Preconditions: Logged in
        Test Data: -
        Expected Result: Each tab loads its screen and the active tab is highlighted; state is retained when switching back."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Dashboard, then Farmer, then Crops'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_166 step 1
                test_flow_steps.append({"step": '1. Tap Dashboard, then Farmer, then Crops', "status": "Planned"})
            with allure.step('2. Observe the active tab and content'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_166 step 2
                test_flow_steps.append({"step": '2. Observe the active tab and content', "status": "Planned"})
            with allure.step('Verify expected result: Each tab loads its screen and the active tab is highlighted; state is retained when switching back.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_166
                test_flow_steps.append({"step": 'Verify: Each tab loads its screen and the active tab is highlighted; state is retained when switching back.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_166_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_168 -- Gesture back navigation works within flows')
    def test_ONBOARDPOS_TC_168(self, driver):
        """Test Type: Positive
        Preconditions: Gesture navigation enabled device
        Test Data: -
        Expected Result: The gesture navigates one step back consistently with the Back button behaviour."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open a deep screen (e.g., Add Crop within onboarding)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_168 step 1
                test_flow_steps.append({"step": '1. Open a deep screen (e.g., Add Crop within onboarding)', "status": "Planned"})
            with allure.step('2. Perform an edge-swipe back gesture'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_168 step 2
                test_flow_steps.append({"step": '2. Perform an edge-swipe back gesture', "status": "Planned"})
            with allure.step('Verify expected result: The gesture navigates one step back consistently with the Back button behaviour.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_168
                test_flow_steps.append({"step": 'Verify: The gesture navigates one step back consistently with the Back button behaviour.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_168_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_170 -- Session restore after app kill')
    def test_ONBOARDPOS_TC_170(self, driver):
        """Test Type: Positive
        Preconditions: User logged in
        Test Data: -
        Expected Result: If the session is valid the user returns to the home/last context without re-login; otherwise a clean login is shown."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Kill the app from recents'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_170 step 1
                test_flow_steps.append({"step": '1. Kill the app from recents', "status": "Planned"})
            with allure.step('2. Relaunch'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_170 step 2
                test_flow_steps.append({"step": '2. Relaunch', "status": "Planned"})
            with allure.step('Verify expected result: If the session is valid the user returns to the home/last context without re-login; otherwise a clean login is shown.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_170
                test_flow_steps.append({"step": 'Verify: If the session is valid the user returns to the home/last context without re-login; otherwise a clean login is shown.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_170_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Security')
    @allure.title('ONBOARDPOS_TC_174 -- Unauthorized access to another Business Unit is blocked')
    def test_ONBOARDPOS_TC_174(self, driver):
        """Test Type: Negative
        Preconditions: Two business units exist
        Test Data: User of BU-A requests BU-B data
        Expected Result: Access is denied (403/empty); a user only sees data for their permitted Business Unit(s)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. As a BU-A user attempt to access BU-B farmer/farm data (via UI or crafted API id)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_174 step 1
                test_flow_steps.append({"step": '1. As a BU-A user attempt to access BU-B farmer/farm data (via UI or crafted API id)', "status": "Planned"})
            with allure.step('2. Observe response'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_174 step 2
                test_flow_steps.append({"step": '2. Observe response', "status": "Planned"})
            with allure.step('Verify expected result: Access is denied (403/empty); a user only sees data for their permitted Business Unit(s).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_174
                test_flow_steps.append({"step": 'Verify: Access is denied (403/empty); a user only sees data for their permitted Business Unit(s).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_174_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_175 -- Session expiry forces re-authentication')
    def test_ONBOARDPOS_TC_175(self, driver):
        """Test Type: Negative
        Preconditions: Logged-in session
        Test Data: Expired/invalid token
        Expected Result: The app detects the expired session and redirects to login; protected data is not shown after expiry."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Let the session/token expire (or invalidate it)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_175 step 1
                test_flow_steps.append({"step": '1. Let the session/token expire (or invalidate it)', "status": "Planned"})
            with allure.step('2. Perform an action requiring the server'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_175 step 2
                test_flow_steps.append({"step": '2. Perform an action requiring the server', "status": "Planned"})
            with allure.step('Verify expected result: The app detects the expired session and redirects to login; protected data is not shown after expiry.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_175
                test_flow_steps.append({"step": 'Verify: The app detects the expired session and redirects to login; protected data is not shown after expiry.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_175_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_178 -- Role-based visibility: Field Agent sees only assigned data')
    def test_ONBOARDPOS_TC_178(self, driver):
        """Test Type: Positive
        Preconditions: Field Agent login
        Test Data: Role: Field Agent
        Expected Result: Field Agent sees only farmers/farms within their assignment; admin-only actions are hidden."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Log in as a Field Agent'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_178 step 1
                test_flow_steps.append({"step": '1. Log in as a Field Agent', "status": "Planned"})
            with allure.step('2. Review the farmer/farm list scope'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_178 step 2
                test_flow_steps.append({"step": '2. Review the farmer/farm list scope', "status": "Planned"})
            with allure.step('Verify expected result: Field Agent sees only farmers/farms within their assignment; admin-only actions are hidden.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_178
                test_flow_steps.append({"step": 'Verify: Field Agent sees only farmers/farms within their assignment; admin-only actions are hidden.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_178_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Accessibility')
    @allure.title('ONBOARDPOS_TC_180 -- Font scaling (large text) does not break layouts')
    def test_ONBOARDPOS_TC_180(self, driver):
        """Test Type: Positive
        Preconditions: Device font scale increased
        Test Data: System font size = Largest
        Expected Result: Text scales without truncation/overlap; screens remain usable and scrollable."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Set the system font size to the largest'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_180 step 1
                test_flow_steps.append({"step": '1. Set the system font size to the largest', "status": "Planned"})
            with allure.step('2. Open Farmer list, filters, Add Crop form'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_180 step 2
                test_flow_steps.append({"step": '2. Open Farmer list, filters, Add Crop form', "status": "Planned"})
            with allure.step('Verify expected result: Text scales without truncation/overlap; screens remain usable and scrollable.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_180
                test_flow_steps.append({"step": 'Verify: Text scales without truncation/overlap; screens remain usable and scrollable.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_180_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_181 -- Touch targets meet minimum size')
    def test_ONBOARDPOS_TC_181(self, driver):
        """Test Type: Positive
        Preconditions: Any list screen
        Test Data: Filter chips, three-dot, call icons
        Expected Result: Interactive controls have a touch target of at least ~48x48 dp and are easily tappable."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Inspect interactive targets (three-dot, call, filter chips)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_181 step 1
                test_flow_steps.append({"step": '1. Inspect interactive targets (three-dot, call, filter chips)', "status": "Planned"})
            with allure.step('2. Verify hit area'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_181 step 2
                test_flow_steps.append({"step": '2. Verify hit area', "status": "Planned"})
            with allure.step('Verify expected result: Interactive controls have a touch target of at least ~48x48 dp and are easily tappable.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_181
                test_flow_steps.append({"step": 'Verify: Interactive controls have a touch target of at least ~48x48 dp and are easily tappable.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_181_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_182 -- Verify that text and buttons are clearly visible against their backgrounds')
    def test_ONBOARDPOS_TC_182(self, driver):
        """Test Type: Positive
        Preconditions: Any screen with text and green action buttons is open.
        Test Data: Green theme buttons / labels
        Expected Result: Text and buttons are clearly visible, meet WCAG AA contrast requirements, and do not rely on colour alone to convey information."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Check the text and green buttons on the screen.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_182 step 1
                test_flow_steps.append({"step": '1. Check the text and green buttons on the screen.', "status": "Planned"})
            with allure.step('2. Verify that the text is clearly visible against the background.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_182 step 2
                test_flow_steps.append({"step": '2. Verify that the text is clearly visible against the background.', "status": "Planned"})
            with allure.step('3. Check that information is not indicated by colour alone.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_182 step 3
                test_flow_steps.append({"step": '3. Check that information is not indicated by colour alone.', "status": "Planned"})
            with allure.step('Verify expected result: Text and buttons are clearly visible, meet WCAG AA contrast requirements, and do not rely on colour alone to convey information.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_182
                test_flow_steps.append({"step": 'Verify: Text and buttons are clearly visible, meet WCAG AA contrast requirements, and do not rely on colour alone to convey information.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_182_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Performance')
    @allure.title('ONBOARDPOS_TC_183 -- Verify that the Farmer List screen loads within the expected time')
    def test_ONBOARDPOS_TC_183(self, driver):
        """Test Type: Positive
        Preconditions: Stable network
        Test Data: ~1350 records dataset
        Expected Result: First page renders within an acceptable threshold (e.g., <= 3s); scrolling stays smooth (no dropped-frame jank)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the app and navigate to the Farmer module.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_183 step 1
                test_flow_steps.append({"step": '1. Open the app and navigate to the Farmer module.', "status": "Planned"})
            with allure.step('2. Measure the time taken for the Farmer List screen to display.'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_183 step 2
                test_flow_steps.append({"step": '2. Measure the time taken for the Farmer List screen to display.', "status": "Planned"})
            with allure.step('3. Scroll through the farmer list and observe its performance'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_183 step 3
                test_flow_steps.append({"step": '3. Scroll through the farmer list and observe its performance', "status": "Planned"})
            with allure.step('Verify expected result: First page renders within an acceptable threshold (e.g., <= 3s); scrolling stays smooth (no dropped-frame jank).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_183
                test_flow_steps.append({"step": 'Verify: First page renders within an acceptable threshold (e.g., <= 3s); scrolling stays smooth (no dropped-frame jank).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_183_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_184 -- Filter and search response time')
    def test_ONBOARDPOS_TC_184(self, driver):
        """Test Type: Positive
        Preconditions: List loaded
        Test Data: Single filter / search keystroke
        Expected Result: Filter and search results return within ~2s; search is debounced to avoid excessive calls."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Apply a filter and time the result'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_184 step 1
                test_flow_steps.append({"step": '1. Apply a filter and time the result', "status": "Planned"})
            with allure.step('2. Type in search and time the debounce/result'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_184 step 2
                test_flow_steps.append({"step": '2. Type in search and time the debounce/result', "status": "Planned"})
            with allure.step('Verify expected result: Filter and search results return within ~2s; search is debounced to avoid excessive calls.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_184
                test_flow_steps.append({"step": 'Verify: Filter and search results return within ~2s; search is debounced to avoid excessive calls.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_184_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_185 -- Save operation completes within threshold')
    def test_ONBOARDPOS_TC_185(self, driver):
        """Test Type: Positive
        Preconditions: Add Crop filled
        Test Data: Add Crop save
        Expected Result: The save completes and confirms within an acceptable time (e.g., <= 3s) or shows progress for longer operations."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Submit an Add Crop form and time until confirmation'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_185 step 1
                test_flow_steps.append({"step": '1. Submit an Add Crop form and time until confirmation', "status": "Planned"})
            with allure.step('Verify expected result: The save completes and confirms within an acceptable time (e.g., <= 3s) or shows progress for longer operations.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_185
                test_flow_steps.append({"step": 'Verify: The save completes and confirms within an acceptable time (e.g., <= 3s) or shows progress for longer operations.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_185_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_186 -- Map/boundary rendering performance on the boundary screen')
    def test_ONBOARDPOS_TC_186(self, driver):
        """Test Type: Positive
        Preconditions: Draw on map / boundary screen open
        Test Data: Dense satellite map area
        Expected Result: The satellite map renders and pan/zoom/draw interactions remain responsive; no ANR."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the Draw on map boundary screen in a dense area'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_186 step 1
                test_flow_steps.append({"step": '1. Open the Draw on map boundary screen in a dense area', "status": "Planned"})
            with allure.step('2. Pan/zoom and draw a polygon'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_186 step 2
                test_flow_steps.append({"step": '2. Pan/zoom and draw a polygon', "status": "Planned"})
            with allure.step('Verify expected result: The satellite map renders and pan/zoom/draw interactions remain responsive; no ANR.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_186
                test_flow_steps.append({"step": 'Verify: The satellite map renders and pan/zoom/draw interactions remain responsive; no ANR.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_186_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Compatibility')
    @allure.title('ONBOARDPOS_TC_187 -- App works across supported Android versions')
    def test_ONBOARDPOS_TC_187(self, driver):
        """Test Type: Positive
        Preconditions: Multiple devices/emulators
        Test Data: Android 10, 12, 14
        Expected Result: Core flows work on all supported Android versions with no version-specific crashes."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Install and run core flows on Android 10, 12 and 14'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_187 step 1
                test_flow_steps.append({"step": '1. Install and run core flows on Android 10, 12 and 14', "status": "Planned"})
            with allure.step('2. Exercise onboarding, filters, boundary capture'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_187 step 2
                test_flow_steps.append({"step": '2. Exercise onboarding, filters, boundary capture', "status": "Planned"})
            with allure.step('Verify expected result: Core flows work on all supported Android versions with no version-specific crashes.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_187
                test_flow_steps.append({"step": 'Verify: Core flows work on all supported Android versions with no version-specific crashes.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_187_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_188 -- Layouts adapt across mobile screen sizes')
    def test_ONBOARDPOS_TC_188(self, driver):
        """Test Type: Positive
        Preconditions: Different screen sizes
        Test Data: Small phone, large phone
        Expected Result: Layouts adapt without clipping/overlap on different screen sizes and densities."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open key screens on a small and a large phone'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_188 step 1
                test_flow_steps.append({"step": '1. Open key screens on a small and a large phone', "status": "Planned"})
            with allure.step('2. Check layout'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_188 step 2
                test_flow_steps.append({"step": '2. Check layout', "status": "Planned"})
            with allure.step('Verify expected result: Layouts adapt without clipping/overlap on different screen sizes and densities.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_188
                test_flow_steps.append({"step": 'Verify: Layouts adapt without clipping/overlap on different screen sizes and densities.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_188_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_189 -- Tablet layout renders correctly')
    def test_ONBOARDPOS_TC_189(self, driver):
        """Test Type: Positive
        Preconditions: Tablet device
        Test Data: 10-inch tablet
        Expected Result: The app is usable on tablet; content scales/reflows appropriately without broken layouts."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Run the app on a tablet'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_189 step 1
                test_flow_steps.append({"step": '1. Run the app on a tablet', "status": "Planned"})
            with allure.step('2. Open list, details and map screens'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_189 step 2
                test_flow_steps.append({"step": '2. Open list, details and map screens', "status": "Planned"})
            with allure.step('Verify expected result: The app is usable on tablet; content scales/reflows appropriately without broken layouts.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_189
                test_flow_steps.append({"step": 'Verify: The app is usable on tablet; content scales/reflows appropriately without broken layouts.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_189_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_190 -- iOS parity for onboarding (if iOS build in scope)')
    def test_ONBOARDPOS_TC_190(self, driver):
        """Test Type: Positive
        Preconditions: iOS build available
        Test Data: iPhone (1179x2556)
        Expected Result: (Inferred) Core onboarding behaves consistently on iOS; boundary sheet and forms render correctly."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Run Add Farmer/Add Farm on iOS'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_190 step 1
                test_flow_steps.append({"step": '1. Run Add Farmer/Add Farm on iOS', "status": "Planned"})
            with allure.step('2. Compare with Android behaviour'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_190 step 2
                test_flow_steps.append({"step": '2. Compare with Android behaviour', "status": "Planned"})
            with allure.step('Verify expected result: (Inferred) Core onboarding behaves consistently on iOS; boundary sheet and forms render correctly.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_190
                test_flow_steps.append({"step": 'Verify: (Inferred) Core onboarding behaves consistently on iOS; boundary sheet and forms render correctly.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_190_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('UI Validation')
    @allure.title('ONBOARDPOS_TC_191 -- Header shows profile, role, notifications and menu')
    def test_ONBOARDPOS_TC_191(self, driver):
        """Test Type: Positive
        Preconditions: Any main screen
        Test Data: Administrator / Field Agent
        Expected Result: Header shows the user avatar, name and role, a notification bell and a menu; tapping the bell/menu opens the respective screen."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Observe the top header on a main screen'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_191 step 1
                test_flow_steps.append({"step": '1. Observe the top header on a main screen', "status": "Planned"})
            with allure.step('Verify expected result: Header shows the user avatar, name and role, a notification bell and a menu; tapping the bell/menu opens the respective screen.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_191
                test_flow_steps.append({"step": 'Verify: Header shows the user avatar, name and role, a notification bell and a menu; tapping the bell/menu opens the respective screen.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_191_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_192 -- Mandatory fields are marked with an asterisk')
    def test_ONBOARDPOS_TC_192(self, driver):
        """Test Type: Positive
        Preconditions: Any create form open
        Test Data: Add Farmer/Farm/Crop forms
        Expected Result: All mandatory fields display a red asterisk (*) and are enforced on submit."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open Add Farmer, Add Farm and Add Crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_192 step 1
                test_flow_steps.append({"step": '1. Open Add Farmer, Add Farm and Add Crop', "status": "Planned"})
            with allure.step('2. Inspect mandatory field labels'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_192 step 2
                test_flow_steps.append({"step": '2. Inspect mandatory field labels', "status": "Planned"})
            with allure.step('Verify expected result: All mandatory fields display a red asterisk (*) and are enforced on submit.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_192
                test_flow_steps.append({"step": 'Verify: All mandatory fields display a red asterisk (*) and are enforced on submit.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_192_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_193 -- In-app push notification does not disrupt an active form')
    def test_ONBOARDPOS_TC_193(self, driver):
        """Test Type: Negative
        Preconditions: A form is being filled
        Test Data: Push: "Baavani Dama sent you a message"
        Expected Result: The notification appears non-modally and does not clear the form or block input; dismiss/tap works as expected."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. While filling Add Farm, receive an in-app notification banner'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_193 step 1
                test_flow_steps.append({"step": '1. While filling Add Farm, receive an in-app notification banner', "status": "Planned"})
            with allure.step('2. Continue'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_193 step 2
                test_flow_steps.append({"step": '2. Continue', "status": "Planned"})
            with allure.step('Verify expected result: The notification appears non-modally and does not clear the form or block input; dismiss/tap works as expected.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_193
                test_flow_steps.append({"step": 'Verify: The notification appears non-modally and does not clear the form or block input; dismiss/tap works as expected.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_193_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_194 -- Auto-capture current GPS location as a boundary point")
    def test_ONBOARDPOS_TC_194(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Stand at a field corner"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_194 step 1
                test_flow_steps.append({"step": "1. Stand at a field corner", "status": "Planned"})
            with allure.step("2. Tap \"Add This Point\" to auto-capture the current GPS position"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_194 step 2
                test_flow_steps.append({"step": "2. Tap \"Add This Point\" to auto-capture the current GPS position", "status": "Planned"})
            with allure.step("3. Repeat around the field"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_194 step 3
                test_flow_steps.append({"step": "3. Repeat around the field", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_194_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_195 -- Selfie/photo capture with camera permission denied (Inferred)")
    def test_ONBOARDPOS_TC_195(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Reach the selfie/photo step with camera permission denied"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_195 step 1
                test_flow_steps.append({"step": "1. Reach the selfie/photo step with camera permission denied", "status": "Planned"})
            with allure.step("2. Observe"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_195 step 2
                test_flow_steps.append({"step": "2. Observe", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_195_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_196 -- Add Boundary from Active farm three-dot (farm without boundary)")
    def test_ONBOARDPOS_TC_196(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open three-dot > Add Boundary on a boundary-less farm"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_196 step 1
                test_flow_steps.append({"step": "1. Open three-dot > Add Boundary on a boundary-less farm", "status": "Planned"})
            with allure.step("2. Choose a capture method"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_196 step 2
                test_flow_steps.append({"step": "2. Choose a capture method", "status": "Planned"})
            with allure.step("3. Capture and Save"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_196 step 3
                test_flow_steps.append({"step": "3. Capture and Save", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_196_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_197 -- GPS/location services disabled prompts user to enable")
    def test_ONBOARDPOS_TC_197(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Turn off device location"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_197 step 1
                test_flow_steps.append({"step": "1. Turn off device location", "status": "Planned"})
            with allure.step("2. Open a boundary capture method"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_197 step 2
                test_flow_steps.append({"step": "2. Open a boundary capture method", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_197_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_198 -- Existing mobile shows farmer details then Add Farm/Crop/Boundary")
    def test_ONBOARDPOS_TC_198(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Enter an existing mobile and Search Farmer"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_198 step 1
                test_flow_steps.append({"step": "1. Enter an existing mobile and Search Farmer", "status": "Planned"})
            with allure.step("2. Review the returned existing farmer details"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_198 step 2
                test_flow_steps.append({"step": "2. Review the returned existing farmer details", "status": "Planned"})
            with allure.step("3. Tap Add Farm and continue to Add Crop and Add Boundary"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_198 step 3
                test_flow_steps.append({"step": "3. Tap Add Farm and continue to Add Crop and Add Boundary", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_198_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Filters')
    @allure.title('ONBOARDPOS_TC_199 -- Searchable filter dropdowns filter their own options')
    def test_ONBOARDPOS_TC_199(self, driver):
        """Test Type: Positive
        Preconditions: Any filter with a search box open
        Test Data: Type in Crop/Business Unit search box
        Expected Result: Each filter's internal search narrows the option list (e.g., Cotton variants), making selection quick in long lists."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the Crop filter and type "Cot" in its search box'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_199 step 1
                test_flow_steps.append({"step": '1. Open the Crop filter and type "Cot" in its search box', "status": "Planned"})
            with allure.step('2. Open Business Unit filter and search a unit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_199 step 2
                test_flow_steps.append({"step": '2. Open Business Unit filter and search a unit', "status": "Planned"})
            with allure.step("Verify expected result: Each filter's internal search narrows the option list (e.g., Cotton variants), making selection quick in long lists."):
                # TODO: Implement assertion for ONBOARDPOS_TC_199
                test_flow_steps.append({"step": "Verify: Each filter's internal search narrows the option list (e.g., Cotton variants), making selection quick in long lists.", "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_199_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_200 -- Transplanted Date mandatory when Sowing Type = Transplanted")
    def test_ONBOARDPOS_TC_200(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Select Sowing Type=Transplanted"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_200 step 1
                test_flow_steps.append({"step": "1. Select Sowing Type=Transplanted", "status": "Planned"})
            with allure.step("2. Leave Transplanted Date empty"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_200 step 2
                test_flow_steps.append({"step": "2. Leave Transplanted Date empty", "status": "Planned"})
            with allure.step("3. Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_200 step 3
                test_flow_steps.append({"step": "3. Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_200_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title("ONBOARDPOS_TC_201 -- No Crop farm can later add crop via three-dot")
    def test_ONBOARDPOS_TC_201(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step("1. Open the crop-less farm three-dot > Add Crop"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_201 step 1
                test_flow_steps.append({"step": "1. Open the crop-less farm three-dot > Add Crop", "status": "Planned"})
            with allure.step("2. Complete and Submit"):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_201 step 2
                test_flow_steps.append({"step": "2. Complete and Submit", "status": "Planned"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_201_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync')
    @allure.title('ONBOARDPOS_TC_202 -- Session expired during sync re-authenticates then completes sync')
    def test_ONBOARDPOS_TC_202(self, driver):
        """Test Type: Negative
        Preconditions: Offline queue pending; token expired
        Test Data: Token expires mid-sync
        Expected Result: App prompts re-login on 401; after re-authentication the queued offline data syncs without loss."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Reconnect with an expired session while offline data is queued'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_202 step 1
                test_flow_steps.append({"step": '1. Reconnect with an expired session while offline data is queued', "status": "Planned"})
            with allure.step('2. Observe sync + auth'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_202 step 2
                test_flow_steps.append({"step": '2. Observe sync + auth', "status": "Planned"})
            with allure.step('Verify expected result: App prompts re-login on 401; after re-authentication the queued offline data syncs without loss.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_202
                test_flow_steps.append({"step": 'Verify: App prompts re-login on 401; after re-authentication the queued offline data syncs without loss.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_202_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Navigation & Interaction')
    @allure.title('ONBOARDPOS_TC_203 -- Notification bell opens the notifications list')
    def test_ONBOARDPOS_TC_203(self, driver):
        """Test Type: Positive
        Preconditions: Any main screen with header
        Test Data: -
        Expected Result: The notifications screen/list opens showing recent notifications; back returns to the previous screen."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap the notification bell in the header'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_203 step 1
                test_flow_steps.append({"step": '1. Tap the notification bell in the header', "status": "Planned"})
            with allure.step('2. Observe'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_203 step 2
                test_flow_steps.append({"step": '2. Observe', "status": "Planned"})
            with allure.step('Verify expected result: The notifications screen/list opens showing recent notifications; back returns to the previous screen.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_203
                test_flow_steps.append({"step": 'Verify: The notifications screen/list opens showing recent notifications; back returns to the previous screen.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_203_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Performance')
    @allure.title('ONBOARDPOS_TC_204 -- Search performance under rapid typing stays responsive')
    def test_ONBOARDPOS_TC_204(self, driver):
        """Test Type: Negative
        Preconditions: Large farmer list loaded
        Test Data: Fast multi-key typing in search
        Expected Result: Input stays responsive; search is debounced so it does not fire a request per keystroke or freeze the UI."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Type quickly and continuously in the Farmer search box'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_204 step 1
                test_flow_steps.append({"step": '1. Type quickly and continuously in the Farmer search box', "status": "Planned"})
            with allure.step('2. Observe responsiveness and calls'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_204 step 2
                test_flow_steps.append({"step": '2. Observe responsiveness and calls', "status": "Planned"})
            with allure.step('Verify expected result: Input stays responsive; search is debounced so it does not fire a request per keystroke or freeze the UI.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_204
                test_flow_steps.append({"step": 'Verify: Input stays responsive; search is debounced so it does not fire a request per keystroke or freeze the UI.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_204_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Role Validation')
    @allure.title('ONBOARDPOS_TC_205 -- Manager login can complete onboarding within assigned scope')
    def test_ONBOARDPOS_TC_205(self, driver):
        """Test Type: Positive
        Preconditions: A Manager account exists with an assigned Business Unit
        Test Data: Role=Manager; Business Unit within manager scope; Crop=Cotton
        Expected Result: Manager can execute the full onboarding flow for farmers within the assigned Business Unit; created farmer appears under the manager scope."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Log in as Manager'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_205 step 1
                test_flow_steps.append({"step": '1. Log in as Manager', "status": "Planned"})
            with allure.step('2. Add > Add New Farmer > complete Farmer, Farm, Crop (Seasonal-Direct), Boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_205 step 2
                test_flow_steps.append({"step": '2. Add > Add New Farmer > complete Farmer, Farm, Crop (Seasonal-Direct), Boundary', "status": "Planned"})
            with allure.step('3. Verify the record'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_205 step 3
                test_flow_steps.append({"step": '3. Verify the record', "status": "Planned"})
            with allure.step('Verify expected result: Manager can execute the full onboarding flow for farmers within the assigned Business Unit; created farmer appears under the manager scope.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_205
                test_flow_steps.append({"step": 'Verify: Manager can execute the full onboarding flow for farmers within the assigned Business Unit; created farmer appears under the manager scope.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_205_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_206 -- Supervisor login can complete onboarding within assigned scope')
    def test_ONBOARDPOS_TC_206(self, driver):
        """Test Type: Positive
        Preconditions: A Supervisor account exists with an assigned scope
        Test Data: Role=Supervisor; assigned area
        Expected Result: Supervisor can execute onboarding for farmers within the assigned scope; permitted actions are available and scoped data only is shown."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Log in as Supervisor'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_206 step 1
                test_flow_steps.append({"step": '1. Log in as Supervisor', "status": "Planned"})
            with allure.step('2. Complete the onboarding flow (Farmer > Farm > Crop > Boundary)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_206 step 2
                test_flow_steps.append({"step": '2. Complete the onboarding flow (Farmer > Farm > Crop > Boundary)', "status": "Planned"})
            with allure.step('3. Verify the record'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_206 step 3
                test_flow_steps.append({"step": '3. Verify the record', "status": "Planned"})
            with allure.step('Verify expected result: Supervisor can execute onboarding for farmers within the assigned scope; permitted actions are available and scoped data only is shown.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_206
                test_flow_steps.append({"step": 'Verify: Supervisor can execute onboarding for farmers within the assigned scope; permitted actions are available and scoped data only is shown.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_206_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_207 -- Onboarding flows run across all four roles per permissions')
    def test_ONBOARDPOS_TC_207(self, driver):
        """Test Type: Positive
        Preconditions: Accounts exist for all four roles
        Test Data: Roles: Administration, Manager, Supervisor, Field Agent
        Expected Result: Each role can perform the flows permitted to it; a consistent permission matrix is honoured across Dashboard/Farmer List/Pending entry points."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. For each role (Admin, Manager, Supervisor, Field Agent) run the core onboarding flows'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_207 step 1
                test_flow_steps.append({"step": '1. For each role (Admin, Manager, Supervisor, Field Agent) run the core onboarding flows', "status": "Planned"})
            with allure.step('2. Note which actions each role can/cannot perform'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_207 step 2
                test_flow_steps.append({"step": '2. Note which actions each role can/cannot perform', "status": "Planned"})
            with allure.step('Verify expected result: Each role can perform the flows permitted to it; a consistent permission matrix is honoured across Dashboard/Farmer List/Pending entry points.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_207
                test_flow_steps.append({"step": 'Verify: Each role can perform the flows permitted to it; a consistent permission matrix is honoured across Dashboard/Farmer List/Pending entry points.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_207_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_208 -- Action not permitted for a role is hidden or denied')
    def test_ONBOARDPOS_TC_208(self, driver):
        """Test Type: Negative
        Preconditions: A role lacks a specific permission (per RBAC config)
        Test Data: Role with restricted permission (e.g., Supervisor delete)
        Expected Result: The restricted control is hidden/disabled in the UI and the API returns 403; the action cannot be performed by an unauthorised role."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Log in as a role that lacks a permission (e.g., delete farmer)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_208 step 1
                test_flow_steps.append({"step": '1. Log in as a role that lacks a permission (e.g., delete farmer)', "status": "Planned"})
            with allure.step('2. Attempt that action via UI and via direct API'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_208 step 2
                test_flow_steps.append({"step": '2. Attempt that action via UI and via direct API', "status": "Planned"})
            with allure.step('Verify expected result: The restricted control is hidden/disabled in the UI and the API returns 403; the action cannot be performed by an unauthorised role.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_208
                test_flow_steps.append({"step": 'Verify: The restricted control is hidden/disabled in the UI and the API returns 403; the action cannot be performed by an unauthorised role.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_208_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Farm Workflow')
    @allure.title('ONBOARDPOS_TC_209 -- Pending Farm (only farm) - Add Crop then Add Boundary completes onboarding')
    def test_ONBOARDPOS_TC_209(self, driver):
        """Test Type: Positive
        Preconditions: A pending farm exists (only farm)
        Test Data: Farm exists with no crop and no boundary; Crop=Maize
        Expected Result: The only-farm record is completed by adding crop and boundary; it progresses out of the pending state."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the pending farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_209 step 1
                test_flow_steps.append({"step": '1. Open the pending farm', "status": "Planned"})
            with allure.step('2. Add Crop (Seasonal-Direct) and Submit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_209 step 2
                test_flow_steps.append({"step": '2. Add Crop (Seasonal-Direct) and Submit', "status": "Planned"})
            with allure.step('3. Add Boundary (Draw on map) and Save'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_209 step 3
                test_flow_steps.append({"step": '3. Add Boundary (Draw on map) and Save', "status": "Planned"})
            with allure.step('4. Verify completion'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_209 step 4
                test_flow_steps.append({"step": '4. Verify completion', "status": "Planned"})
            with allure.step('Verify expected result: The only-farm record is completed by adding crop and boundary; it progresses out of the pending state.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_209
                test_flow_steps.append({"step": 'Verify: The only-farm record is completed by adding crop and boundary; it progresses out of the pending state.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_209_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Crop Workflow')
    @allure.title('ONBOARDPOS_TC_210 -- Pending Crop (crop present, no boundary) - Add Boundary via Draw on Map completes farm')
    def test_ONBOARDPOS_TC_210(self, driver):
        """Test Type: Positive
        Preconditions: A farm exists with crop but missing boundary (Pending Crop state)
        Test Data: Farm has a crop but no boundary
        Expected Result: The boundary is added to the crop-bearing farm; the farm is completed and no longer flagged as pending boundary."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the Pending Crop farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_210 step 1
                test_flow_steps.append({"step": '1. Open the Pending Crop farm', "status": "Planned"})
            with allure.step('2. Choose Add Boundary > Draw on map'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_210 step 2
                test_flow_steps.append({"step": '2. Choose Add Boundary > Draw on map', "status": "Planned"})
            with allure.step('3. Draw the polygon and Save Boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_210 step 3
                test_flow_steps.append({"step": '3. Draw the polygon and Save Boundary', "status": "Planned"})
            with allure.step('Verify expected result: The boundary is added to the crop-bearing farm; the farm is completed and no longer flagged as pending boundary.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_210
                test_flow_steps.append({"step": 'Verify: The boundary is added to the crop-bearing farm; the farm is completed and no longer flagged as pending boundary.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_210_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_211 -- Pending Crop - Add Boundary via Walk & Select completes farm')
    def test_ONBOARDPOS_TC_211(self, driver):
        """Test Type: Positive
        Preconditions: Pending Crop farm; GPS enabled
        Test Data: Walk & select capture
        Expected Result: The Walk & select boundary is saved for the crop-bearing farm and completes it."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the Pending Crop farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_211 step 1
                test_flow_steps.append({"step": '1. Open the Pending Crop farm', "status": "Planned"})
            with allure.step('2. Add Boundary > Walk & select'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_211 step 2
                test_flow_steps.append({"step": '2. Add Boundary > Walk & select', "status": "Planned"})
            with allure.step('3. Capture points and Save & Approve'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_211 step 3
                test_flow_steps.append({"step": '3. Capture points and Save & Approve', "status": "Planned"})
            with allure.step('Verify expected result: The Walk & select boundary is saved for the crop-bearing farm and completes it.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_211
                test_flow_steps.append({"step": 'Verify: The Walk & select boundary is saved for the crop-bearing farm and completes it.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_211_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Boundary Workflow')
    @allure.title('ONBOARDPOS_TC_212 -- Pending Boundary (boundary present, no crop) - Add Crop completes farm')
    def test_ONBOARDPOS_TC_212(self, driver):
        """Test Type: Positive
        Preconditions: A farm exists with a boundary but missing crop (Pending Boundary state)
        Test Data: Farm has boundary but no crop; Crop=Sweet Orange (Perennial)
        Expected Result: The crop is added to the boundary-bearing farm; the farm is completed and leaves the pending state."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the Pending Boundary farm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_212 step 1
                test_flow_steps.append({"step": '1. Open the Pending Boundary farm', "status": "Planned"})
            with allure.step('2. Add Crop and enter details'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_212 step 2
                test_flow_steps.append({"step": '2. Add Crop and enter details', "status": "Planned"})
            with allure.step('3. Submit'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_212 step 3
                test_flow_steps.append({"step": '3. Submit', "status": "Planned"})
            with allure.step('Verify expected result: The crop is added to the boundary-bearing farm; the farm is completed and leaves the pending state.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_212
                test_flow_steps.append({"step": 'Verify: The crop is added to the boundary-bearing farm; the farm is completed and leaves the pending state.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_212_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Crop Workflow')
    @allure.title('ONBOARDPOS_TC_213 -- Pending Crop - Add Boundary offline (Offline Boundary Capture) then sync')
    def test_ONBOARDPOS_TC_213(self, driver):
        """Test Type: Positive
        Preconditions: Pending Crop farm; device offline; tiles downloaded
        Test Data: Offline; Offline Boundary Capture
        Expected Result: Boundary is captured and saved locally offline, then syncs on reconnect; the farm is completed with no data loss."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Go offline'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_213 step 1
                test_flow_steps.append({"step": '1. Go offline', "status": "Planned"})
            with allure.step('2. Open the Pending Crop farm > Add Boundary > Offline Boundary Capture'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_213 step 2
                test_flow_steps.append({"step": '2. Open the Pending Crop farm > Add Boundary > Offline Boundary Capture', "status": "Planned"})
            with allure.step('3. Capture points, Save & Approve'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_213 step 3
                test_flow_steps.append({"step": '3. Capture points, Save & Approve', "status": "Planned"})
            with allure.step('4. Reconnect and sync'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_213 step 4
                test_flow_steps.append({"step": '4. Reconnect and sync', "status": "Planned"})
            with allure.step('Verify expected result: Boundary is captured and saved locally offline, then syncs on reconnect; the farm is completed with no data loss.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_213
                test_flow_steps.append({"step": 'Verify: Boundary is captured and saved locally offline, then syncs on reconnect; the farm is completed with no data loss.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_213_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crops Tab - Farm Card')
    @allure.title('ONBOARDPOS_TC_214 -- Bottom Crops > Select Crop > Farm Card three-dot actions are available')
    def test_ONBOARDPOS_TC_214(self, driver):
        """Test Type: Positive
        Preconditions: A crop with farms exists
        Test Data: Bottom nav Crops entry
        Expected Result: From the Crops entry point the farm card three-dot offers the same context-appropriate actions (Overview, Edit/Delete Farm, Edit/Delete/Add Crop, Edit/Add Boundary) as from the Farmer Farms entry."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Tap Crops in bottom nav'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_214 step 1
                test_flow_steps.append({"step": '1. Tap Crops in bottom nav', "status": "Planned"})
            with allure.step('2. Select a crop to view its farm cards'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_214 step 2
                test_flow_steps.append({"step": '2. Select a crop to view its farm cards', "status": "Planned"})
            with allure.step('3. Open a farm card three-dot menu'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_214 step 3
                test_flow_steps.append({"step": '3. Open a farm card three-dot menu', "status": "Planned"})
            with allure.step('4. Verify actions'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_214 step 4
                test_flow_steps.append({"step": '4. Verify actions', "status": "Planned"})
            with allure.step('Verify expected result: From the Crops entry point the farm card three-dot offers the same context-appropriate actions (Overview, Edit/Delete Farm, Edit/Delete/Add Crop, Edit/Add Boundary) as from the Farmer Farms entry.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_214
                test_flow_steps.append({"step": 'Verify: From the Crops entry point the farm card three-dot offers the same context-appropriate actions (Overview, Edit/Delete Farm, Edit/Delete/Add Crop, Edit/Add Boundary) as from the Farmer Farms entry.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_214_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Boundary')
    @allure.title('ONBOARDPOS_TC_215 -- Edit Boundary is not available in Offline mode')
    def test_ONBOARDPOS_TC_215(self, driver):
        """Test Type: Negative
        Preconditions: A farm with a boundary; device offline
        Test Data: Device offline
        Expected Result: Edit Boundary is unavailable/disabled while offline; the app indicates it requires an online connection."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Go offline'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_215 step 1
                test_flow_steps.append({"step": '1. Go offline', "status": "Planned"})
            with allure.step('2. Open the farm card three-dot menu'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_215 step 2
                test_flow_steps.append({"step": '2. Open the farm card three-dot menu', "status": "Planned"})
            with allure.step('3. Look for Edit Boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_215 step 3
                test_flow_steps.append({"step": '3. Look for Edit Boundary', "status": "Planned"})
            with allure.step('Verify expected result: Edit Boundary is unavailable/disabled while offline; the app indicates it requires an online connection.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_215
                test_flow_steps.append({"step": 'Verify: Edit Boundary is unavailable/disabled while offline; the app indicates it requires an online connection.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_215_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_216 -- Edit Boundary supports the Draw on Map method only')
    def test_ONBOARDPOS_TC_216(self, driver):
        """Test Type: Positive
        Preconditions: A farm with a boundary; online
        Test Data: Edit Boundary online
        Expected Result: Editing a boundary opens the Draw on Map editor only (Walk & select / Offline capture are not offered for edit); edits save correctly."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open three-dot > Edit Boundary (online)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_216 step 1
                test_flow_steps.append({"step": '1. Open three-dot > Edit Boundary (online)', "status": "Planned"})
            with allure.step('2. Observe the available capture method(s)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_216 step 2
                test_flow_steps.append({"step": '2. Observe the available capture method(s)', "status": "Planned"})
            with allure.step('Verify expected result: Editing a boundary opens the Draw on Map editor only (Walk & select / Offline capture are not offered for edit); edits save correctly.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_216
                test_flow_steps.append({"step": 'Verify: Editing a boundary opens the Draw on Map editor only (Walk & select / Offline capture are not offered for edit); edits save correctly.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_216_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Intercrop')
    @allure.title('ONBOARDPOS_TC_217 -- Delete Intercrop option is not available separately')
    def test_ONBOARDPOS_TC_217(self, driver):
        """Test Type: Negative
        Preconditions: A perennial crop has an intercrop added
        Test Data: Perennial crop with an intercrop
        Expected Result: There is no separate Delete Intercrop option; the intercrop is managed only through its parent perennial crop."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open the perennial crop with an intercrop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_217 step 1
                test_flow_steps.append({"step": '1. Open the perennial crop with an intercrop', "status": "Planned"})
            with allure.step('2. Look for a standalone Delete Intercrop action'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_217 step 2
                test_flow_steps.append({"step": '2. Look for a standalone Delete Intercrop action', "status": "Planned"})
            with allure.step('Verify expected result: There is no separate Delete Intercrop option; the intercrop is managed only through its parent perennial crop.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_217
                test_flow_steps.append({"step": 'Verify: There is no separate Delete Intercrop option; the intercrop is managed only through its parent perennial crop.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_217_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_218 -- Deleting the perennial main crop also removes its intercrop')
    def test_ONBOARDPOS_TC_218(self, driver):
        """Test Type: Positive
        Preconditions: A perennial crop with an intercrop exists
        Test Data: Perennial=Mango + Intercrop=Bengal Gram
        Expected Result: Deleting the perennial main crop cascades and removes the associated intercrop; no orphan intercrop remains."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Delete the perennial main crop and confirm'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_218 step 1
                test_flow_steps.append({"step": '1. Delete the perennial main crop and confirm', "status": "Planned"})
            with allure.step('2. Check for the intercrop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_218 step 2
                test_flow_steps.append({"step": '2. Check for the intercrop', "status": "Planned"})
            with allure.step('Verify expected result: Deleting the perennial main crop cascades and removes the associated intercrop; no orphan intercrop remains.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_218
                test_flow_steps.append({"step": 'Verify: Deleting the perennial main crop cascades and removes the associated intercrop; no orphan intercrop remains.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_218_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_219 -- Editing the perennial crop allows editing the associated intercrop')
    def test_ONBOARDPOS_TC_219(self, driver):
        """Test Type: Positive
        Preconditions: A perennial crop with an intercrop exists
        Test Data: Edit intercrop duration/dates within perennial
        Expected Result: The intercrop is editable from within the perennial crop edit screen and changes are saved."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open three-dot > Edit Crop on the perennial'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_219 step 1
                test_flow_steps.append({"step": '1. Open three-dot > Edit Crop on the perennial', "status": "Planned"})
            with allure.step('2. Edit the intercrop fields (name/duration/dates)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_219 step 2
                test_flow_steps.append({"step": '2. Edit the intercrop fields (name/duration/dates)', "status": "Planned"})
            with allure.step('3. Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_219 step 3
                test_flow_steps.append({"step": '3. Update', "status": "Planned"})
            with allure.step('Verify expected result: The intercrop is editable from within the perennial crop edit screen and changes are saved.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_219
                test_flow_steps.append({"step": 'Verify: The intercrop is editable from within the perennial crop edit screen and changes are saved.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_219_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_220 -- Intercrop cannot exist without a perennial main crop')
    def test_ONBOARDPOS_TC_220(self, driver):
        """Test Type: Negative
        Preconditions: Add/Edit Crop screen open
        Test Data: Attempt intercrop on seasonal/unknown/no main crop
        Expected Result: The system does not allow an intercrop without a perennial main crop; the intercrop section is unavailable in those cases."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Attempt to add an intercrop when the main crop is seasonal/unknown or no main crop is set'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_220 step 1
                test_flow_steps.append({"step": '1. Attempt to add an intercrop when the main crop is seasonal/unknown or no main crop is set', "status": "Planned"})
            with allure.step('Verify expected result: The system does not allow an intercrop without a perennial main crop; the intercrop section is unavailable in those cases.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_220
                test_flow_steps.append({"step": 'Verify: The system does not allow an intercrop without a perennial main crop; the intercrop section is unavailable in those cases.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_220_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_221 -- Seasonal crop never displays the Intercrop section')
    def test_ONBOARDPOS_TC_221(self, driver):
        """Test Type: Negative
        Preconditions: Add/Edit Crop for a seasonal crop
        Test Data: Crop=Brinjal (Seasonal)
        Expected Result: No Intercrop section is shown for seasonal crops."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select a seasonal crop (e.g., Brinjal)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_221 step 1
                test_flow_steps.append({"step": '1. Select a seasonal crop (e.g., Brinjal)', "status": "Planned"})
            with allure.step('2. Inspect the form for an Intercrop section'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_221 step 2
                test_flow_steps.append({"step": '2. Inspect the form for an Intercrop section', "status": "Planned"})
            with allure.step('Verify expected result: No Intercrop section is shown for seasonal crops.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_221
                test_flow_steps.append({"step": 'Verify: No Intercrop section is shown for seasonal crops.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_221_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_222 -- Unknown crop never displays the Intercrop section')
    def test_ONBOARDPOS_TC_222(self, driver):
        """Test Type: Negative
        Preconditions: Add/Edit Crop for an unknown crop
        Test Data: Crop=Unknown
        Expected Result: No Intercrop section is shown for unknown crops."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Select Crop=Unknown'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_222 step 1
                test_flow_steps.append({"step": '1. Select Crop=Unknown', "status": "Planned"})
            with allure.step('2. Inspect the form for an Intercrop section'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_222 step 2
                test_flow_steps.append({"step": '2. Inspect the form for an Intercrop section', "status": "Planned"})
            with allure.step('Verify expected result: No Intercrop section is shown for unknown crops.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_222
                test_flow_steps.append({"step": 'Verify: No Intercrop section is shown for unknown crops.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_222_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_223 -- Edit intercrop type inside a perennial crop (seasonal <-> perennial)')
    def test_ONBOARDPOS_TC_223(self, driver):
        """Test Type: Positive
        Preconditions: Perennial crop with a seasonal intercrop
        Test Data: Intercrop changed Bengal Gram(Seasonal) -> Sugarcane(Perennial/Ratoon)
        Expected Result: Changing the intercrop type updates the relevant intercrop fields (duration/sowing type/R cycle/dates) and saves correctly."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Edit Crop on the perennial'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_223 step 1
                test_flow_steps.append({"step": '1. Edit Crop on the perennial', "status": "Planned"})
            with allure.step('2. Change the Inter-Crop to a different type (e.g., seasonal to a perennial/ratoon crop)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_223 step 2
                test_flow_steps.append({"step": '2. Change the Inter-Crop to a different type (e.g., seasonal to a perennial/ratoon crop)', "status": "Planned"})
            with allure.step('3. Observe the intercrop fields update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_223 step 3
                test_flow_steps.append({"step": '3. Observe the intercrop fields update', "status": "Planned"})
            with allure.step('4. Update'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_223 step 4
                test_flow_steps.append({"step": '4. Update', "status": "Planned"})
            with allure.step('Verify expected result: Changing the intercrop type updates the relevant intercrop fields (duration/sowing type/R cycle/dates) and saves correctly.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_223
                test_flow_steps.append({"step": 'Verify: Changing the intercrop type updates the relevant intercrop fields (duration/sowing type/R cycle/dates) and saves correctly.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_223_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Card States')
    @allure.title('ONBOARDPOS_TC_224 -- State A - Only Farm: correct sections and options')
    def test_ONBOARDPOS_TC_224(self, driver):
        """Test Type: Positive
        Preconditions: A farm card in "only farm" state (any entry point)
        Test Data: Farm with no crop and no boundary
        Expected Result: Farm details are shown; crop and boundary sections are hidden; Add Crop is available; Edit Farm and Delete Farm are available."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open a farm card that has no crop and no boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_224 step 1
                test_flow_steps.append({"step": '1. Open a farm card that has no crop and no boundary', "status": "Planned"})
            with allure.step('2. Inspect displayed sections and available actions'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_224 step 2
                test_flow_steps.append({"step": '2. Inspect displayed sections and available actions', "status": "Planned"})
            with allure.step('Verify expected result: Farm details are shown; crop and boundary sections are hidden; Add Crop is available; Edit Farm and Delete Farm are available.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_224
                test_flow_steps.append({"step": 'Verify: Farm details are shown; crop and boundary sections are hidden; Add Crop is available; Edit Farm and Delete Farm are available.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_224_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_225 -- State B - Farm + Crop (no boundary): options and intercrop display rule')
    def test_ONBOARDPOS_TC_225(self, driver):
        """Test Type: Positive
        Preconditions: A farm card in "farm + crop" state
        Test Data: Farm + Perennial crop with intercrop; no boundary
        Expected Result: Farm and crop details are shown; boundary section is hidden; Add Boundary, Edit Crop and Delete Crop are available; intercrop details are shown only for perennial crops (not for seasonal/unknown)."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open a farm card that has a crop but no boundary'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_225 step 1
                test_flow_steps.append({"step": '1. Open a farm card that has a crop but no boundary', "status": "Planned"})
            with allure.step('2. Inspect sections and actions'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_225 step 2
                test_flow_steps.append({"step": '2. Inspect sections and actions', "status": "Planned"})
            with allure.step('3. Check intercrop display for perennial vs seasonal/unknown'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_225 step 3
                test_flow_steps.append({"step": '3. Check intercrop display for perennial vs seasonal/unknown', "status": "Planned"})
            with allure.step('Verify expected result: Farm and crop details are shown; boundary section is hidden; Add Boundary, Edit Crop and Delete Crop are available; intercrop details are shown only for perennial crops (not for seasonal/unknown).'):
                # TODO: Implement assertion for ONBOARDPOS_TC_225
                test_flow_steps.append({"step": 'Verify: Farm and crop details are shown; boundary section is hidden; Add Boundary, Edit Crop and Delete Crop are available; intercrop details are shown only for perennial crops (not for seasonal/unknown).', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_225_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_226 -- State C - Farm + Boundary (no crop): options and edit-boundary online-only')
    def test_ONBOARDPOS_TC_226(self, driver):
        """Test Type: Positive
        Preconditions: A farm card in "farm + boundary" state
        Test Data: Farm + boundary; no crop
        Expected Result: Farm details and boundary are shown; crop section is hidden; Add Crop is available; Edit Boundary is available online only; Delete Farm is available."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open a farm card that has a boundary but no crop'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_226 step 1
                test_flow_steps.append({"step": '1. Open a farm card that has a boundary but no crop', "status": "Planned"})
            with allure.step('2. Inspect sections and actions'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_226 step 2
                test_flow_steps.append({"step": '2. Inspect sections and actions', "status": "Planned"})
            with allure.step('Verify expected result: Farm details and boundary are shown; crop section is hidden; Add Crop is available; Edit Boundary is available online only; Delete Farm is available.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_226
                test_flow_steps.append({"step": 'Verify: Farm details and boundary are shown; crop section is hidden; Add Crop is available; Edit Boundary is available online only; Delete Farm is available.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_226_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.title('ONBOARDPOS_TC_227 -- State D - Farm + Crop + Boundary: full sections and actions')
    def test_ONBOARDPOS_TC_227(self, driver):
        """Test Type: Positive
        Preconditions: A farm card in the complete state
        Test Data: Complete farm (crop + boundary)
        Expected Result: Farm, crop and boundary details are all shown; Overview, Edit/Delete Farm, Edit/Delete Crop and Edit Boundary are available; intercrop shown for perennial only."""
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            with allure.step('1. Open a complete farm card (crop + boundary)'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_227 step 1
                test_flow_steps.append({"step": '1. Open a complete farm card (crop + boundary)', "status": "Planned"})
            with allure.step('2. Inspect sections and actions'):
                # TODO: Implement page-object action / assertion for ONBOARDPOS_TC_227 step 2
                test_flow_steps.append({"step": '2. Inspect sections and actions', "status": "Planned"})
            with allure.step('Verify expected result: Farm, crop and boundary details are all shown; Overview, Edit/Delete Farm, Edit/Delete Crop and Edit Boundary are available; intercrop shown for perennial only.'):
                # TODO: Implement assertion for ONBOARDPOS_TC_227
                test_flow_steps.append({"step": 'Verify: Farm, crop and boundary details are all shown; Overview, Edit/Delete Farm, Edit/Delete Crop and Edit Boundary are available; intercrop shown for perennial only.', "status": "Pending assertion"})
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/ONBOARDPOS_TC_227_flow.json", "w") as f:
                json.dump(test_flow_steps, f, indent=4)
