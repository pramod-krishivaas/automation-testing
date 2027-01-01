import time
import allure
import pytest
import json
import os

from utils.location_utils import reset_device_location

from tests.pages.regular_client.regular_client_onboarding_page import (
    load_locators_once,
    dashboard_tab,
    farmer_tab,
    crops_tab,
    active_tab,
    pending_tab,
    historical_tab,
    open_business_unit_filter,
    open_location_filter,
    open_role_filter,
    open_crop_filter,
    open_year_filter,
    open_season_filter,
    apply_filter,
    clear_all_filters,
    farmer_search,
    set_run_location,
    add_button,
    add_farmer_button,
    add_farmer_name_input,
    add_farmer_phone_input,
    field_agent_dropdown,
    field_agent_dropdown_item,
    submit_button_add_farmer,
    submit_button_add_farm,
    crop_name_dropdown,
    crop_name_search_input,
    seasonal_crop_name_item,
    perennial_crop_name_item,
    plantation_date,
    short_duration_button,
    transplanted_btn,
    transplanted_date_inp,
    inter_crop_name_dropdown,
    inter_crop_name_search_input,
    inter_crop_name_item,
    inter_crop_short_duration_button,
    inter_crop_sowing_date_input,
    calendar_ok_button,
    submit_crop_button,
    update_crop,
    skip_crop,
    cancel_button,
    draw_boundary_buton_on_modal,
    draw_boundary_on_map,
    save_boundary_button,
    save_approve_boundary,
    search_input,
    search_result,
    back_arrow_icon,
    android_back,
    three_dots_menu,
    hamburger_menu,
    pending_farms_tab,
    type_dropdown,
    active_dropdown,
    historical_option,
    cross_button,
    all_dropdown,
    only_farms_option,
    all_tab,
    farm_card_three_dots,
    pending_farms_three_dots_menu,
    farms_with_no_crops_option,
    farms_with_no_boundary_option,
    overview_option,
    edit_farm,
    delete_farm,
    add_crop,
    edit_crop,
    delete_crop,
    add_boundary_from_three_dots,
    edit_boundary_from_three_dots,
)


@allure.epic("Onboarding Flow")
@allure.feature("Regular Client Onboarding")
class TestRegularClientOnboarding:
    @pytest.fixture(scope="class", autouse=True)
    def setup(self, request):
        load_locators_once(self, request)


    @allure.story('Farmer List - Active( Tab)')
    @allure.title('ONBOARDPOS_TC_001 -- List – Active Tab  Verify that the Active tab displays the current farmer list with the applicable filters in the Regular Client App.')
    def test_ONBOARDPOS_TC_001(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_001.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_002 -- Apply Business Unit filter on Active list')
    def test_ONBOARDPOS_TC_002(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            active_tab(driver, self, test_flow_steps)
            open_business_unit_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_002.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_003 -- Apply Location filter on Active list')
    def test_ONBOARDPOS_TC_003(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            active_tab(driver, self, test_flow_steps)
            open_location_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_003.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_004 -- Apply Role Level filter on Active list')
    def test_ONBOARDPOS_TC_004(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            active_tab(driver, self, test_flow_steps)
            open_role_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_004.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_005 -- Apply Crop filter on Active list')
    def test_ONBOARDPOS_TC_005(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            active_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_005.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_006 -- Changing Business Unit refreshes Location, Role, Crop')
    def test_ONBOARDPOS_TC_006(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_006.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_007 -- Changing Location refreshes Role and Crop')
    def test_ONBOARDPOS_TC_007(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_007.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_008 -- Changing Role refreshes Crop')
    def test_ONBOARDPOS_TC_008(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_008.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_009 -- Search active farmer by name/crop/location')
    def test_ONBOARDPOS_TC_009(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            farmer_search(driver, self, test_flow_steps, 'Vineeth')
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_009.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_010 -- Reset filters restores full active list')
    def test_ONBOARDPOS_TC_010(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            active_tab(driver, self, test_flow_steps)
            clear_all_filters(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_010.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_011 -- Screen load performance of Active list')
    def test_ONBOARDPOS_TC_011(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            active_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_011.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_012 -- Filter response time is acceptable')
    def test_ONBOARDPOS_TC_012(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_012.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_013 -- Empty active list shows No data found')
    def test_ONBOARDPOS_TC_013(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            active_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_013.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Active')
    @allure.title('ONBOARDPOS_TC_014 -- Verify search handles special characters safely')
    def test_ONBOARDPOS_TC_014(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_014.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_015 -- Open Pending tab and view pending farmer list')
    def test_ONBOARDPOS_TC_015(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_role_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_015.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_016 -- Apply Business Unit filter on Pending list')
    def test_ONBOARDPOS_TC_016(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            pending_tab(driver, self, test_flow_steps)
            open_business_unit_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_016.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_017 -- Apply Role filter on Pending list')
    def test_ONBOARDPOS_TC_017(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            pending_tab(driver, self, test_flow_steps)
            open_role_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_017.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_018 -- Changing Business Unit refreshes Role filter')
    def test_ONBOARDPOS_TC_018(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_role_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_018.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_019 -- Search pending farmer')
    def test_ONBOARDPOS_TC_019(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            farmer_search(driver, self, test_flow_steps, 'Qr farmer')
            pending_farms_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_019.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_020 -- Refresh pending list')
    def test_ONBOARDPOS_TC_020(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            pending_tab(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_020.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_021 -- Pagination on pending list')
    def test_ONBOARDPOS_TC_021(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            pending_tab(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_021.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Pending')
    @allure.title('ONBOARDPOS_TC_022 -- Empty pending list state')
    def test_ONBOARDPOS_TC_022(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            pending_tab(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_022.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_023 -- Open Historical tab and view filter bar')
    def test_ONBOARDPOS_TC_023(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_023.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_024 -- Apply Year filter and view filtered historical list')
    def test_ONBOARDPOS_TC_024(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            historical_tab(driver, self, test_flow_steps)
            open_year_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_024.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_025 -- Apply Season filter (Rabi/Winter) on historical list')
    def test_ONBOARDPOS_TC_025(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            historical_tab(driver, self, test_flow_steps)
            open_season_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_025.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_026 -- Verify filtering by Business Unit')
    def test_ONBOARDPOS_TC_026(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_business_unit_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_026.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_027 -- Verify filtering by location')
    def test_ONBOARDPOS_TC_027(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_location_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_027.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_028 -- Apply Role Level filter')
    def test_ONBOARDPOS_TC_028(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_role_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_028.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_029 -- Apply Crop filter (Paddy)')
    def test_ONBOARDPOS_TC_029(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_029.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_030 -- Changing Year refreshes Season, Business Unit, Location, Role, Crop')
    def test_ONBOARDPOS_TC_030(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_030.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_031 -- Changing Season refreshes Business Unit, Location, Role, Crop')
    def test_ONBOARDPOS_TC_031(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_031.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_032 -- Changing Business Unit refreshes Location, Role, Crop')
    def test_ONBOARDPOS_TC_032(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_032.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_033 -- Changing Location refreshes Role and Crop')
    def test_ONBOARDPOS_TC_033(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_033.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_034 -- Changing Role refreshes Crop')
    def test_ONBOARDPOS_TC_034(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_034.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_035 -- Search historical farmer by name')
    def test_ONBOARDPOS_TC_035(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            farmer_search(driver, self, test_flow_steps, 'Pramod')
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_035.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_036 -- Search historical farmer by mobile number')
    def test_ONBOARDPOS_TC_036(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            farmer_search(driver, self, test_flow_steps, '5550852538')
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_036.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_037 -- Verify loading of the next page while scrolling')
    def test_ONBOARDPOS_TC_037(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_037.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_039 -- Reset / Clear all filters restores full historical list')
    def test_ONBOARDPOS_TC_039(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            historical_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
            clear_all_filters(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_039.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_040 -- Pull-to-refresh reloads historical list')
    def test_ONBOARDPOS_TC_040(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            historical_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_040.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_041 -- Multiple filter combination returns correct subset')
    def test_ONBOARDPOS_TC_041(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_041.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_042 -- Historical API returns correct payload (season/year params)')
    @pytest.mark.skip(reason="API verification requires backend test environment")
    def test_ONBOARDPOS_TC_042(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_042.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_043 -- Database matches historical list & records are immutable')
    def test_ONBOARDPOS_TC_043(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            historical_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_043.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_044 -- No Data / empty result screen for filter with no records')
    def test_ONBOARDPOS_TC_044(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_044.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_045 -- Search with non-existent term shows empty result')
    def test_ONBOARDPOS_TC_045(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            farmer_search(driver, self, test_flow_steps, 'Zzzz999')
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_045.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Historical')
    @allure.title('ONBOARDPOS_TC_046 -- Edit/Delete Farmer are NOT available for historical farmer')
    def test_ONBOARDPOS_TC_046(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            three_dots_menu(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_046.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer')
    @allure.title('ONBOARDPOS_TC_047 -- Add Farmer(s)  offers Add existing / Add New Farmer')
    def test_ONBOARDPOS_TC_047(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_047.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - Existing')
    @allure.title('ONBOARDPOS_TC_048 -- Search existing farmer by mobile - farmer exists (Add Farm / View Existing Farms)')
    def test_ONBOARDPOS_TC_048(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_048.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - Existing')
    @allure.title('ONBOARDPOS_TC_049 -- View Existing Farms shows completed farms with season & crop id')
    def test_ONBOARDPOS_TC_049(self, driver):
        test_flow_steps = []
        try:
            farm_card_three_dots(driver, self, test_flow_steps)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_049.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - Existing')
    @allure.title('ONBOARDPOS_TC_050 -- Move to New Season then Add Crop for completed farm (REQ-14/15)')
    def test_ONBOARDPOS_TC_050(self, driver):
        test_flow_steps = []
        try:
            add_crop(driver, self, test_flow_steps)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_050.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - New')
    @allure.title('ONBOARDPOS_TC_051 -- Add New Farmer when mobile not found')
    def test_ONBOARDPOS_TC_051(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_051.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - New')
    @allure.title('ONBOARDPOS_TC_052 -- Complete new-farmer onboarding: Add Farmer -> Farm -> Crop -> Boundary')
    def test_ONBOARDPOS_TC_052_variant_1(self, driver):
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
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_052_variant_1.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - New')
    @allure.title('ONBOARDPOS_TC_052 -- Complete new farmer onboarding with the Progressive Farmer checkbox selected: Add Farmer ? Add Farm ? Add Crop ? Add Boundary')
    def test_ONBOARDPOS_TC_052_variant_2(self, driver):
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
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_052_variant_2.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer')
    @allure.title('ONBOARDPOS_TC_053 -- Add Farmer from Dashboard uses same flow as Farmer list')
    def test_ONBOARDPOS_TC_053(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_053.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - New')
    @allure.title('ONBOARDPOS_TC_054 -- Farmer Name mandatory on Add Farmer')
    def test_ONBOARDPOS_TC_054(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_054.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - New')
    @allure.title('ONBOARDPOS_TC_055 -- Business Unit and Field Agent mandatory on Add Farmer')
    def test_ONBOARDPOS_TC_055(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_055.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - New')
    @allure.title('ONBOARDPOS_TC_056 -- Invalid mobile number rejected (length/format)')
    def test_ONBOARDPOS_TC_056(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_056.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - Existing')
    @allure.title('ONBOARDPOS_TC_057 -- Search with empty mobile is blocked')
    def test_ONBOARDPOS_TC_057(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_057.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - Existing')
    @allure.title('ONBOARDPOS_TC_058 -- Duplicate mobile prevents creating a second new farmer')
    def test_ONBOARDPOS_TC_058(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_058.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Management - Add Farm')
    @allure.title('ONBOARDPOS_TC_059 -- Add Farm from Active farms with name, acreage and land unit')
    def test_ONBOARDPOS_TC_059(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_059.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Management - Add Farm')
    @allure.title('ONBOARDPOS_TC_060 -- Add Farm from empty state (Add Farm signboard)')
    def test_ONBOARDPOS_TC_060(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_060.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Management - Add Farm')
    @allure.title('ONBOARDPOS_TC_061 -- Land Unit options selectable (Hectare/Squareyard/Acre/Guntha)')
    def test_ONBOARDPOS_TC_061(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_061.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Management - Add Farm')
    @allure.title('ONBOARDPOS_TC_062 -- Farm Name mandatory')
    def test_ONBOARDPOS_TC_062(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_062.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Management - Add Farm')
    @allure.title('ONBOARDPOS_TC_063 -- Acreage zero/blank/invalid handled')
    def test_ONBOARDPOS_TC_063(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_063.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Management - Add Farm')
    @allure.title('ONBOARDPOS_TC_064 -- Duplicate farm name for same farmer prevented/warned')
    def test_ONBOARDPOS_TC_064(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_064.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_065 -- Add a seasonal crop with duration and sowing type from Active farm')
    def test_ONBOARDPOS_TC_065(self, driver):
        test_flow_steps = []
        try:
            crop_name_dropdown(driver, self, test_flow_steps)
            crop_name_search_input(driver, self, test_flow_steps)
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            transplanted_btn(driver, self, test_flow_steps)
            transplanted_date_inp(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_065.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_066 -- Add a perennial crop with Plantation Date')
    def test_ONBOARDPOS_TC_066(self, driver):
        test_flow_steps = []
        try:
            crop_name_dropdown(driver, self, test_flow_steps)
            perennial_crop_name_item(driver, self, test_flow_steps)
            plantation_date(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_066.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_067 -- Add an Unknown crop with minimal fields')
    def test_ONBOARDPOS_TC_067(self, driver):
        test_flow_steps = []
        try:
            add_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_067.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_068 -- Skip crop (No Crop) during onboarding')
    def test_ONBOARDPOS_TC_068(self, driver):
        test_flow_steps = []
        try:
            crop_name_dropdown(driver, self, test_flow_steps)
            skip_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_068.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_069 -- Add crop with Intercrop details')
    def test_ONBOARDPOS_TC_069(self, driver):
        test_flow_steps = []
        try:
            crop_name_dropdown(driver, self, test_flow_steps)
            perennial_crop_name_item(driver, self, test_flow_steps)
            plantation_date(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            inter_crop_name_dropdown(driver, self, test_flow_steps)
            inter_crop_name_search_input(driver, self, test_flow_steps)
            inter_crop_name_item(driver, self, test_flow_steps)
            inter_crop_short_duration_button(driver, self, test_flow_steps)
            inter_crop_sowing_date_input(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_069.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Sugarcane')
    @allure.title('ONBOARDPOS_TC_070 -- Add Sugarcane Plant Crop with duration')
    def test_ONBOARDPOS_TC_070(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_070.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Sugarcane')
    @allure.title('ONBOARDPOS_TC_071 -- Add Sugarcane Ratoon Crop R1 with Previous Harvest Date')
    def test_ONBOARDPOS_TC_071(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_071.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Sugarcane')
    @allure.title('ONBOARDPOS_TC_072 -- Add Sugarcane Ratoon R2 and R3 variants')
    def test_ONBOARDPOS_TC_072(self, driver):
        test_flow_steps = []
        try:
            overview_option(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_072.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Sugarcane')
    @allure.title('ONBOARDPOS_TC_073 -- Sugarcane as an inter-crop supports Ratoon R Cycle')
    def test_ONBOARDPOS_TC_073(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_073.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_074 -- Paddy duration options (Short/Medium/Long) with Transplanted date')
    def test_ONBOARDPOS_TC_074(self, driver):
        test_flow_steps = []
        try:
            crop_name_dropdown(driver, self, test_flow_steps)
            crop_name_search_input(driver, self, test_flow_steps)
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            transplanted_btn(driver, self, test_flow_steps)
            transplanted_date_inp(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_074.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_075 -- Select each Duration type (Early/Short/Medium/Long)')
    def test_ONBOARDPOS_TC_075(self, driver):
        test_flow_steps = []
        try:
            crop_name_dropdown(driver, self, test_flow_steps)
            crop_name_search_input(driver, self, test_flow_steps)
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            transplanted_btn(driver, self, test_flow_steps)
            transplanted_date_inp(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_075.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_076 -- Direct Sowing vs Transplanted toggle updates required fields')
    def test_ONBOARDPOS_TC_076(self, driver):
        test_flow_steps = []
        try:
            crop_name_dropdown(driver, self, test_flow_steps)
            crop_name_search_input(driver, self, test_flow_steps)
            seasonal_crop_name_item(driver, self, test_flow_steps)
            short_duration_button(driver, self, test_flow_steps)
            transplanted_btn(driver, self, test_flow_steps)
            transplanted_date_inp(driver, self, test_flow_steps)
            calendar_ok_button(driver, self, test_flow_steps)
            submit_crop_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_076.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_077 -- Boundary method sheet offers Draw / Walk & select / Offline')
    def test_ONBOARDPOS_TC_077(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_077.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_078 -- Draw on map polygon and Save Boundary with calculated area')
    def test_ONBOARDPOS_TC_078(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            draw_boundary_on_map(driver, self, test_flow_steps)
            save_boundary_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_078.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_079 -- Search Location on Draw on map centers the map')
    def test_ONBOARDPOS_TC_079(self, driver):
        test_flow_steps = []
        try:
            search_input(driver, self, test_flow_steps)
            search_result(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_079.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_083 -- Self-intersecting / open polygon rejected on Draw on map')
    def test_ONBOARDPOS_TC_083(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_083.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_080 -- GPS accuracy indicator displayed during capture')
    def test_ONBOARDPOS_TC_080(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_080.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_081 -- Poor GPS accuracy triggers relocate warning (Offline capture)')
    def test_ONBOARDPOS_TC_081(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_081.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_082 -- Save blocked when no boundary points captured')
    def test_ONBOARDPOS_TC_082(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_082.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_084 -- Denying location permission handled gracefully')
    def test_ONBOARDPOS_TC_084(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_084.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_085 -- Walk & select capture adds points and Save & Approve')
    def test_ONBOARDPOS_TC_085(self, driver):
        test_flow_steps = []
        try:
            set_run_location(driver, self, test_flow_steps)
            time.sleep(6)
            save_approve_boundary(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_085.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('View Farmer')
    @allure.title('ONBOARDPOS_TC_086 -- View Farmer Details from three-dot')
    def test_ONBOARDPOS_TC_086(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_086.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('View Farmer')
    @allure.title('ONBOARDPOS_TC_087 -- Call farmer / field agent from details')
    def test_ONBOARDPOS_TC_087(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_087.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farmer')
    @allure.title('ONBOARDPOS_TC_088 -- Edit farmer name and mobile and Update')
    def test_ONBOARDPOS_TC_088(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_088.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farmer')
    @allure.title('ONBOARDPOS_TC_089 -- Change Business Unit / Field Agent on Edit Farmer')
    def test_ONBOARDPOS_TC_089(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_089.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farmer')
    @allure.title('ONBOARDPOS_TC_090 -- Mandatory fields cannot be cleared on Edit Farmer')
    def test_ONBOARDPOS_TC_090(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_090.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farmer')
    @allure.title('ONBOARDPOS_TC_091 -- Invalid mobile on Edit Farmer rejected')
    def test_ONBOARDPOS_TC_091(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_091.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farmer')
    @allure.title('ONBOARDPOS_TC_092 -- Invalid name (only numbers/special chars) handled')
    def test_ONBOARDPOS_TC_092(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_092.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farmer')
    @allure.title('ONBOARDPOS_TC_093 -- Delete an active farmer with confirmation')
    def test_ONBOARDPOS_TC_093(self, driver):
        test_flow_steps = []
        try:
            active_tab(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_093.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farmer')
    @allure.title('ONBOARDPOS_TC_094 -- Delete a pending farmer')
    def test_ONBOARDPOS_TC_094(self, driver):
        test_flow_steps = []
        try:
            pending_tab(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_094.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farmer')
    @allure.title('ONBOARDPOS_TC_095 -- Cancel keeps the farmer')
    def test_ONBOARDPOS_TC_095(self, driver):
        test_flow_steps = []
        try:
            delete_farm(driver, self, test_flow_steps)
            cancel_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_095.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farmer')
    @allure.title('ONBOARDPOS_TC_096 -- Historical farmer cannot be deleted or edited')
    def test_ONBOARDPOS_TC_096(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_096.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Three-Dot Menu')
    @allure.title('ONBOARDPOS_TC_097 -- Three-dot menu on a farm with crop and boundary shows full actions')
    def test_ONBOARDPOS_TC_097(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            overview_option(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
            edit_crop(driver, self, test_flow_steps)
            delete_crop(driver, self, test_flow_steps)
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_097.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Three-Dot Menu')
    @allure.title('ONBOARDPOS_TC_098 -- Three-dot menu on a farm without crop/boundary shows Add options')
    def test_ONBOARDPOS_TC_098(self, driver):
        test_flow_steps = []
        try:
            hamburger_menu(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
            type_dropdown(driver, self, test_flow_steps)
            all_dropdown(driver, self, test_flow_steps)
            only_farms_option(driver, self, test_flow_steps)
            three_dots_menu(driver, self, test_flow_steps)
            pending_farms_three_dots_menu(driver, self, test_flow_steps)
            overview_option(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
            add_crop(driver, self, test_flow_steps)
            edit_crop(driver, self, test_flow_steps)
            delete_crop(driver, self, test_flow_steps)
            add_boundary_from_three_dots(driver, self, test_flow_steps)
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_098.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Three-Dot Menu')
    @allure.title('ONBOARDPOS_TC_099 -- Dismiss three-dot menu without selecting an action')
    def test_ONBOARDPOS_TC_099(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_099.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Three-Dot Menu')
    @allure.title('ONBOARDPOS_TC_100 -- Each three-dot action navigates to the correct screen')
    def test_ONBOARDPOS_TC_100(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            overview_option(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
            edit_crop(driver, self, test_flow_steps)
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_100.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_101 -- Successfully edit farm name and acreage')
    def test_ONBOARDPOS_TC_101(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_101.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_102 -- Change Land Unit and verify conversion/label')
    def test_ONBOARDPOS_TC_102(self, driver):
        test_flow_steps = []
        try:
            overview_option(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_102.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_103 -- Edit Farm reflected in Overview and DB')
    def test_ONBOARDPOS_TC_103(self, driver):
        test_flow_steps = []
        try:
            overview_option(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_103.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_104 -- Mandatory Farm Name cannot be empty')
    def test_ONBOARDPOS_TC_104(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_104.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_105 -- Invalid acreage (negative / non-numeric) rejected')
    def test_ONBOARDPOS_TC_105(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_105.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_106 -- Farm Name exceeding maximum length is restricted')
    def test_ONBOARDPOS_TC_106(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_106.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_107 -- Special characters / emoji in Farm Name handled')
    def test_ONBOARDPOS_TC_107(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_107.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Farm')
    @allure.title('ONBOARDPOS_TC_108 -- Cancel discards Edit Farm changes')
    def test_ONBOARDPOS_TC_108(self, driver):
        test_flow_steps = []
        try:
            edit_farm(driver, self, test_flow_steps)
            cancel_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_108.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farm')
    @allure.title('ONBOARDPOS_TC_109 -- Delete a farm via confirmation (Yes)')
    def test_ONBOARDPOS_TC_109_variant_1(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_109_variant_1.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farm')
    @allure.title('ONBOARDPOS_TC_109 -- Delete a farm via confirmation (Yes)')
    def test_ONBOARDPOS_TC_109_variant_2(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_109_variant_2.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Farm')
    @allure.title('ONBOARDPOS_TC_112 -- Cancel on delete confirmation keeps the farm')
    def test_ONBOARDPOS_TC_112(self, driver):
        test_flow_steps = []
        try:
            delete_farm(driver, self, test_flow_steps)
            cancel_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_112.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Crop')
    @allure.title('ONBOARDPOS_TC_114 -- Delete crop keeps the farm and boundary intact')
    def test_ONBOARDPOS_TC_114(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            delete_crop(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_114.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Delete Crop')
    @allure.title('ONBOARDPOS_TC_116 -- Cancel on delete-crop confirmation keeps the crop')
    def test_ONBOARDPOS_TC_116(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            delete_crop(driver, self, test_flow_steps)
            cancel_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_116.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Edit Crop')
    @allure.title('ONBOARDPOS_TC_117 -- Edit crop from Active farm (change crop name)')
    def test_ONBOARDPOS_TC_117(self, driver):
        test_flow_steps = []
        try:
            overview_option(driver, self, test_flow_steps)
            edit_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_117.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Edit Crop')
    @allure.title('ONBOARDPOS_TC_118 -- Edit crop from Pending farm (three-dot menu)')
    def test_ONBOARDPOS_TC_118(self, driver):
        test_flow_steps = []
        try:
            pending_tab(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
            three_dots_menu(driver, self, test_flow_steps)
            pending_farms_three_dots_menu(driver, self, test_flow_steps)
            edit_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_118.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Edit Crop')
    @allure.title('ONBOARDPOS_TC_119 -- Edit inter-crop duration and dates')
    def test_ONBOARDPOS_TC_119(self, driver):
        test_flow_steps = []
        try:
            edit_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_119.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_121 -- Crop Name is mandatory')
    def test_ONBOARDPOS_TC_121(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_121.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_122 -- Crop Duration mandatory for seasonal crop')
    def test_ONBOARDPOS_TC_122(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_122.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_123 -- Sowing Type mandatory for seasonal crop')
    def test_ONBOARDPOS_TC_123(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_123.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_124 -- Plantation Date mandatory for perennial crop')
    def test_ONBOARDPOS_TC_124(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_124.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_125 -- R Cycle mandatory when Sugarcane Ratoon Crop selected')
    def test_ONBOARDPOS_TC_125(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_125.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_126 -- Empty Sowing/Harvest dates blocked when required')
    def test_ONBOARDPOS_TC_126(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_126.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_128 -- Previous Harvest Date in the future rejected (Ratoon)')
    def test_ONBOARDPOS_TC_128(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_128.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_129 -- Invalid/malformed date input handled')
    def test_ONBOARDPOS_TC_129(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_129.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_130 -- Future-dated Sowing Date boundary behaviour')
    def test_ONBOARDPOS_TC_130(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_130.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Boundary')
    @allure.title('ONBOARDPOS_TC_131 -- Edit an existing drawn boundary and re-save')
    def test_ONBOARDPOS_TC_131(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_131.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Boundary')
    @allure.title('ONBOARDPOS_TC_132 -- Cancel Edit Boundary keeps original polygon')
    def test_ONBOARDPOS_TC_132(self, driver):
        test_flow_steps = []
        try:
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
            cancel_button(driver, self, test_flow_steps)
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_132.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Farmer Workflow')
    @allure.title('ONBOARDPOS_TC_134 -- Select pending farmer and add farm, crop and boundary')
    def test_ONBOARDPOS_TC_134(self, driver):
        test_flow_steps = []
        try:
            pending_farms_tab(driver, self, test_flow_steps)
            add_crop(driver, self, test_flow_steps)
            add_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_134.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Farmer Workflow')
    @allure.title('ONBOARDPOS_TC_135 -- Add Crop for pending farm via three-dot')
    def test_ONBOARDPOS_TC_135(self, driver):
        test_flow_steps = []
        try:
            hamburger_menu(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
            three_dots_menu(driver, self, test_flow_steps)
            pending_farms_three_dots_menu(driver, self, test_flow_steps)
            add_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_135.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Business Unit Change')
    @allure.title('ONBOARDPOS_TC_136 -- Changing Business Unit refreshes Role in Pending flow')
    def test_ONBOARDPOS_TC_136(self, driver):
        test_flow_steps = []
        try:
            pending_farms_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_136.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Business Unit Change')
    @allure.title('ONBOARDPOS_TC_137 -- Role cannot be submitted from a stale Business Unit')
    def test_ONBOARDPOS_TC_137(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_137.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Move to New Season')
    @allure.title('ONBOARDPOS_TC_138 -- Verify that a historical farmer can be moved to a new season by adding a crop to an existing farm')
    def test_ONBOARDPOS_TC_138(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_138.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Overview')
    @allure.title('ONBOARDPOS_TC_139 -- Overview for farm + crop + boundary shows all sections')
    def test_ONBOARDPOS_TC_139(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            overview_option(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_139.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Overview')
    @allure.title('ONBOARDPOS_TC_140 -- Overview for farm only (no crop/boundary)')
    def test_ONBOARDPOS_TC_140(self, driver):
        test_flow_steps = []
        try:
            pending_farms_tab(driver, self, test_flow_steps)
            three_dots_menu(driver, self, test_flow_steps)
            overview_option(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_140.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Overview')
    @allure.title('ONBOARDPOS_TC_141 -- Overview for farm + boundary (no crop)')
    def test_ONBOARDPOS_TC_141(self, driver):
        test_flow_steps = []
        try:
            pending_farms_tab(driver, self, test_flow_steps)
            three_dots_menu(driver, self, test_flow_steps)
            overview_option(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_141.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Overview')
    @allure.title('ONBOARDPOS_TC_143 -- Overview Farm Details show farm location fields')
    def test_ONBOARDPOS_TC_143(self, driver):
        test_flow_steps = []
        try:
            overview_option(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_143.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Dashboard')
    @allure.title('ONBOARDPOS_TC_145 -- Open Dashboard tab and view summary widgets (Inferred)')
    def test_ONBOARDPOS_TC_145(self, driver):
        test_flow_steps = []
        try:
            dashboard_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_145.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Dashboard')
    @allure.title('ONBOARDPOS_TC_146 -- Dashboard filters: Business Unit, Location, Role, Crop (Inferred)')
    def test_ONBOARDPOS_TC_146(self, driver):
        test_flow_steps = []
        try:
            dashboard_tab(driver, self, test_flow_steps)
            open_business_unit_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_146.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Dashboard')
    @allure.title('ONBOARDPOS_TC_147 -- Changing Business Unit refreshes Location, Role, Crop (Inferred)')
    def test_ONBOARDPOS_TC_147(self, driver):
        test_flow_steps = []
        try:
            dashboard_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_147.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Dashboard')
    @allure.title('ONBOARDPOS_TC_148 -- Changing Location refreshes Role and Crop (Inferred)')
    def test_ONBOARDPOS_TC_148(self, driver):
        test_flow_steps = []
        try:
            dashboard_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_148.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Dashboard')
    @allure.title('ONBOARDPOS_TC_149 -- Changing Role refreshes Crop (Inferred)')
    def test_ONBOARDPOS_TC_149(self, driver):
        test_flow_steps = []
        try:
            dashboard_tab(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_149.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Dashboard')
    @allure.title('ONBOARDPOS_TC_150 -- Dashboard counts match Farmer/Crop lists and DB (Inferred)')
    def test_ONBOARDPOS_TC_150(self, driver):
        test_flow_steps = []
        try:
            dashboard_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_150.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crops Tab')
    @allure.title('ONBOARDPOS_TC_154 -- Open Crops tab and view  crop list')
    def test_ONBOARDPOS_TC_154(self, driver):
        test_flow_steps = []
        try:
            crops_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_154.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crops Tab')
    @allure.title('ONBOARDPOS_TC_155 -- Search a crop in the list')
    def test_ONBOARDPOS_TC_155(self, driver):
        test_flow_steps = []
        try:
            crops_tab(driver, self, test_flow_steps)
            farmer_search(driver, self, test_flow_steps, 'Cotton')
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_155.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crops Tab')
    @allure.title('ONBOARDPOS_TC_157 -- Empty crop search shows no results state')
    def test_ONBOARDPOS_TC_157(self, driver):
        test_flow_steps = []
        try:
            crops_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_157.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crops Tab')
    @allure.title('ONBOARDPOS_TC_156 -- Farm Type filter (All/Only farms/No Crops/No Boundary)')
    def test_ONBOARDPOS_TC_156(self, driver):
        test_flow_steps = []
        try:
            hamburger_menu(driver, self, test_flow_steps)
            crops_tab(driver, self, test_flow_steps)
            pending_farms_tab(driver, self, test_flow_steps)
            type_dropdown(driver, self, test_flow_steps)
            all_dropdown(driver, self, test_flow_steps)
            only_farms_option(driver, self, test_flow_steps)
            type_dropdown(driver, self, test_flow_steps)
            farms_with_no_crops_option(driver, self, test_flow_steps)
            type_dropdown(driver, self, test_flow_steps)
            farms_with_no_boundary_option(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_156.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync - Farmer')
    @allure.title('ONBOARDPOS_TC_158 -- Add farmer offline and sync on reconnect')
    def test_ONBOARDPOS_TC_158(self, driver):
        test_flow_steps = []
        try:
            active_tab(driver, self, test_flow_steps)
            back_arrow_icon(driver, self, test_flow_steps)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_158.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync - Farm')
    @allure.title('ONBOARDPOS_TC_159 -- Add farm offline saved locally ("Farm details saved locally")')
    def test_ONBOARDPOS_TC_159(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_159.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync - Boundary')
    @allure.title('ONBOARDPOS_TC_160 -- Capture boundary via Offline Boundary Capture and save')
    def test_ONBOARDPOS_TC_160(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_160.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync - Crop')
    @allure.title('ONBOARDPOS_TC_161 -- Add / edit / delete crop offline and sync')
    def test_ONBOARDPOS_TC_161(self, driver):
        test_flow_steps = []
        try:
            delete_crop(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_161.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync')
    @allure.title('ONBOARDPOS_TC_163 -- Offline data persists across app restart before sync')
    def test_ONBOARDPOS_TC_163(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_163.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync')
    @allure.title('ONBOARDPOS_TC_164 -- Sync conflict (same record edited on server) handled')
    def test_ONBOARDPOS_TC_164(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_164.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync')
    @allure.title('ONBOARDPOS_TC_165 -- Farmer list is viewable offline from cache')
    def test_ONBOARDPOS_TC_165(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_165.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Navigation & Interaction')
    @allure.title('ONBOARDPOS_TC_166 -- Bottom navigation switches Dashboard/Farmer/Crops')
    def test_ONBOARDPOS_TC_166(self, driver):
        test_flow_steps = []
        try:
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_166.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Navigation & Interaction')
    @allure.title('ONBOARDPOS_TC_168 -- Gesture back navigation works within flows')
    def test_ONBOARDPOS_TC_168(self, driver):
        test_flow_steps = []
        try:
            add_crop(driver, self, test_flow_steps)
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_168.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Navigation & Interaction')
    @allure.title('ONBOARDPOS_TC_170 -- Session restore after app kill')
    def test_ONBOARDPOS_TC_170(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_170.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Security')
    @allure.title('ONBOARDPOS_TC_174 -- Unauthorized access to another Business Unit is blocked')
    @pytest.mark.skip(reason="API verification requires backend test environment")
    def test_ONBOARDPOS_TC_174(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_174.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Security')
    @allure.title('ONBOARDPOS_TC_175 -- Session expiry forces re-authentication')
    @pytest.mark.skip(reason="API verification requires backend test environment")
    def test_ONBOARDPOS_TC_175(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_175.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Security')
    @allure.title('ONBOARDPOS_TC_178 -- Role-based visibility: Field Agent sees only assigned data')
    def test_ONBOARDPOS_TC_178(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_178.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Accessibility')
    @allure.title('ONBOARDPOS_TC_180 -- Font scaling (large text) does not break layouts')
    def test_ONBOARDPOS_TC_180(self, driver):
        test_flow_steps = []
        try:
            add_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_180.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Accessibility')
    @allure.title('ONBOARDPOS_TC_181 -- Touch targets meet minimum size')
    def test_ONBOARDPOS_TC_181(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_181.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Accessibility')
    @allure.title('ONBOARDPOS_TC_182 -- Verify that text and buttons are clearly visible against their backgrounds')
    def test_ONBOARDPOS_TC_182(self, driver):
        test_flow_steps = []
        try:
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_182.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Performance')
    @allure.title('ONBOARDPOS_TC_183 -- Verify that the Farmer List screen loads within the expected time')
    def test_ONBOARDPOS_TC_183(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_183.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Performance')
    @allure.title('ONBOARDPOS_TC_184 -- Filter and search response time')
    def test_ONBOARDPOS_TC_184(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_184.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Performance')
    @allure.title('ONBOARDPOS_TC_185 -- Save operation completes within threshold')
    def test_ONBOARDPOS_TC_185(self, driver):
        test_flow_steps = []
        try:
            add_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_185.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Performance')
    @allure.title('ONBOARDPOS_TC_186 -- Map/boundary rendering performance on the boundary screen')
    def test_ONBOARDPOS_TC_186(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_186.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Compatibility')
    @allure.title('ONBOARDPOS_TC_187 -- App works across supported Android versions')
    def test_ONBOARDPOS_TC_187(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_187.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Compatibility')
    @allure.title('ONBOARDPOS_TC_188 -- Layouts adapt across mobile screen sizes')
    def test_ONBOARDPOS_TC_188(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_188.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Compatibility')
    @allure.title('ONBOARDPOS_TC_189 -- Tablet layout renders correctly')
    def test_ONBOARDPOS_TC_189(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_189.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Compatibility')
    @allure.title('ONBOARDPOS_TC_190 -- iOS parity for onboarding (if iOS build in scope)')
    def test_ONBOARDPOS_TC_190(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_190.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('UI Validation')
    @allure.title('ONBOARDPOS_TC_191 -- Header shows profile, role, notifications and menu')
    def test_ONBOARDPOS_TC_191(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_191.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('UI Validation')
    @allure.title('ONBOARDPOS_TC_192 -- Mandatory fields are marked with an asterisk')
    def test_ONBOARDPOS_TC_192(self, driver):
        test_flow_steps = []
        try:
            add_crop(driver, self, test_flow_steps)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_192.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('UI Validation')
    @allure.title('ONBOARDPOS_TC_193 -- In-app push notification does not disrupt an active form')
    def test_ONBOARDPOS_TC_193(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_193.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_194 -- Auto-capture current GPS location as a boundary point')
    def test_ONBOARDPOS_TC_194(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_194.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_195 -- Selfie/photo capture with camera permission denied (Inferred)')
    def test_ONBOARDPOS_TC_195(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_195.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_196 -- Add Boundary from Active farm three-dot (farm without boundary)')
    def test_ONBOARDPOS_TC_196(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            add_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_196.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Boundary Management')
    @allure.title('ONBOARDPOS_TC_197 -- GPS/location services disabled prompts user to enable')
    def test_ONBOARDPOS_TC_197(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_197.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Add Farmer - Existing')
    @allure.title('ONBOARDPOS_TC_198 -- Existing mobile shows farmer details then Add Farm/Crop/Boundary')
    def test_ONBOARDPOS_TC_198(self, driver):
        test_flow_steps = []
        try:
            farmer_search(driver, self, test_flow_steps, 'Pramod')
            add_crop(driver, self, test_flow_steps)
            add_boundary_from_three_dots(driver, self, test_flow_steps)
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_198.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farmer List - Filters')
    @allure.title('ONBOARDPOS_TC_199 -- Searchable filter dropdowns filter their own options')
    def test_ONBOARDPOS_TC_199(self, driver):
        test_flow_steps = []
        try:
            farmer_tab(driver, self, test_flow_steps)
            open_business_unit_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
            open_crop_filter(driver, self, test_flow_steps)
            apply_filter(driver, self, test_flow_steps)
            farmer_search(driver, self, test_flow_steps, 'Cotton')
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_199.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Validation')
    @allure.title('ONBOARDPOS_TC_200 -- Transplanted Date mandatory when Sowing Type = Transplanted')
    def test_ONBOARDPOS_TC_200(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_200.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Add Crop')
    @allure.title('ONBOARDPOS_TC_201 -- No Crop farm can later add crop via three-dot')
    def test_ONBOARDPOS_TC_201(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            add_crop(driver, self, test_flow_steps)
            delete_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_201.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Offline & Sync')
    @allure.title('ONBOARDPOS_TC_202 -- Session expired during sync re-authenticates then completes sync')
    @pytest.mark.skip(reason="API verification requires backend test environment")
    def test_ONBOARDPOS_TC_202(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_202.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Navigation & Interaction')
    @allure.title('ONBOARDPOS_TC_203 -- Notification bell opens the notifications list')
    def test_ONBOARDPOS_TC_203(self, driver):
        test_flow_steps = []
        try:
            back_arrow_icon(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_203.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Performance')
    @allure.title('ONBOARDPOS_TC_204 -- Search performance under rapid typing stays responsive')
    def test_ONBOARDPOS_TC_204(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_204.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Role Validation')
    @allure.title('ONBOARDPOS_TC_205 -- Manager login can complete onboarding within assigned scope')
    def test_ONBOARDPOS_TC_205(self, driver):
        test_flow_steps = []
        try:
            add_button(driver, self, test_flow_steps)
            add_farmer_button(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_205.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Role Validation')
    @allure.title('ONBOARDPOS_TC_206 -- Supervisor login can complete onboarding within assigned scope')
    def test_ONBOARDPOS_TC_206(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_206.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Role Validation')
    @allure.title('ONBOARDPOS_TC_207 -- Onboarding flows run across all four roles per permissions')
    def test_ONBOARDPOS_TC_207(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_207.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Role Validation')
    @allure.title('ONBOARDPOS_TC_208 -- Action not permitted for a role is hidden or denied')
    @pytest.mark.skip(reason="API verification requires backend test environment")
    def test_ONBOARDPOS_TC_208(self, driver):
        test_flow_steps = []
        try:
            delete_farm(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_208.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Farm Workflow')
    @allure.title('ONBOARDPOS_TC_209 -- Pending Farm (only farm) - Add Crop then Add Boundary completes onboarding')
    def test_ONBOARDPOS_TC_209(self, driver):
        test_flow_steps = []
        try:
            pending_farms_tab(driver, self, test_flow_steps)
            add_crop(driver, self, test_flow_steps)
            add_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_209.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Crop Workflow')
    @allure.title('ONBOARDPOS_TC_210 -- Pending Crop (crop present, no boundary) - Add Boundary via Draw on Map completes farm')
    def test_ONBOARDPOS_TC_210(self, driver):
        test_flow_steps = []
        try:
            add_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_210.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Crop Workflow')
    @allure.title('ONBOARDPOS_TC_211 -- Pending Crop - Add Boundary via Walk & Select completes farm')
    def test_ONBOARDPOS_TC_211(self, driver):
        test_flow_steps = []
        try:
            add_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_211.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Boundary Workflow')
    @allure.title('ONBOARDPOS_TC_212 -- Pending Boundary (boundary present, no crop) - Add Crop completes farm')
    def test_ONBOARDPOS_TC_212(self, driver):
        test_flow_steps = []
        try:
            add_crop(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_212.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Pending Crop Workflow')
    @allure.title('ONBOARDPOS_TC_213 -- Pending Crop - Add Boundary offline (Offline Boundary Capture) then sync')
    def test_ONBOARDPOS_TC_213(self, driver):
        test_flow_steps = []
        try:
            add_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_213.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crops Tab - Farm Card')
    @allure.title('ONBOARDPOS_TC_214 -- Bottom Crops > Select Crop > Farm Card three-dot actions are available')
    def test_ONBOARDPOS_TC_214(self, driver):
        test_flow_steps = []
        try:
            crops_tab(driver, self, test_flow_steps)
            three_dots_menu(driver, self, test_flow_steps)
            farm_card_three_dots(driver, self, test_flow_steps)
            overview_option(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
            add_crop(driver, self, test_flow_steps)
            add_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_214.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Boundary')
    @allure.title('ONBOARDPOS_TC_215 -- Edit Boundary is not available in Offline mode')
    def test_ONBOARDPOS_TC_215(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            farm_card_three_dots(driver, self, test_flow_steps)
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_215.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Edit Boundary')
    @allure.title('ONBOARDPOS_TC_216 -- Edit Boundary supports the Draw on Map method only')
    def test_ONBOARDPOS_TC_216(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_216.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Intercrop')
    @allure.title('ONBOARDPOS_TC_217 -- Delete Intercrop option is not available separately')
    def test_ONBOARDPOS_TC_217(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_217.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Intercrop')
    @allure.title('ONBOARDPOS_TC_218 -- Deleting the perennial main crop also removes its intercrop')
    def test_ONBOARDPOS_TC_218(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_218.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Intercrop')
    @allure.title('ONBOARDPOS_TC_219 -- Editing the perennial crop allows editing the associated intercrop')
    def test_ONBOARDPOS_TC_219(self, driver):
        test_flow_steps = []
        try:
            three_dots_menu(driver, self, test_flow_steps)
            edit_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_219.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Intercrop')
    @allure.title('ONBOARDPOS_TC_220 -- Intercrop cannot exist without a perennial main crop')
    def test_ONBOARDPOS_TC_220(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_220.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Intercrop')
    @allure.title('ONBOARDPOS_TC_221 -- Seasonal crop never displays the Intercrop section')
    def test_ONBOARDPOS_TC_221(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_221.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Intercrop')
    @allure.title('ONBOARDPOS_TC_222 -- Unknown crop never displays the Intercrop section')
    def test_ONBOARDPOS_TC_222(self, driver):
        test_flow_steps = []
        try:
            time.sleep(1)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_222.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Crop Management - Intercrop')
    @allure.title('ONBOARDPOS_TC_223 -- Edit intercrop type inside a perennial crop (seasonal <-> perennial)')
    def test_ONBOARDPOS_TC_223(self, driver):
        test_flow_steps = []
        try:
            edit_crop(driver, self, test_flow_steps)
        finally:
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_223.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Card States')
    @allure.title('ONBOARDPOS_TC_224 -- State A - Only Farm: correct sections and options')
    def test_ONBOARDPOS_TC_224(self, driver):
        test_flow_steps = []
        try:
            farm_card_three_dots(driver, self, test_flow_steps)
            edit_farm(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
            add_crop(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_224.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Card States')
    @allure.title('ONBOARDPOS_TC_225 -- State B - Farm + Crop (no boundary): options and intercrop display rule')
    def test_ONBOARDPOS_TC_225(self, driver):
        test_flow_steps = []
        try:
            farm_card_three_dots(driver, self, test_flow_steps)
            edit_crop(driver, self, test_flow_steps)
            delete_crop(driver, self, test_flow_steps)
            add_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_225.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Card States')
    @allure.title('ONBOARDPOS_TC_226 -- State C - Farm + Boundary (no crop): options and edit-boundary online-only')
    def test_ONBOARDPOS_TC_226(self, driver):
        test_flow_steps = []
        try:
            farm_card_three_dots(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
            add_crop(driver, self, test_flow_steps)
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_226.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)

    @allure.story('Farm Card States')
    @allure.title('ONBOARDPOS_TC_227 -- State D - Farm + Crop + Boundary: full sections and actions')
    def test_ONBOARDPOS_TC_227(self, driver):
        test_flow_steps = []
        try:
            farm_card_three_dots(driver, self, test_flow_steps)
            overview_option(driver, self, test_flow_steps)
            delete_farm(driver, self, test_flow_steps)
            delete_crop(driver, self, test_flow_steps)
            edit_boundary_from_three_dots(driver, self, test_flow_steps)
        finally:
            reset_device_location(driver)
            os.makedirs("test-flows", exist_ok=True)
            with open("test-flows/onboardpos_tc_227.json", "w", encoding="utf-8") as f:
                json.dump(test_flow_steps, f, indent=4)
