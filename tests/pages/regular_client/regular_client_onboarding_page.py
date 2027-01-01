import time
import allure
import pytest
import json
import os
import re
import sys
import io
from PIL import Image, ImageChops

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException, NoSuchElementException
from tests.utils.wait_utils import open_date_picker, smart_click, scroll_and_click_text, wait_until_displayed
from utils.ui_actions import android_back_func, generate_mobile_number, set_input_value
from utils.location_utils import (
    BOUNDARY_PX_ALLOWED, PRESS_MS, RETRY_PRESS_MS, area_changed, area_snapshot, boundary_corners,
    boundary_pixels, cell_location, cells_for_run, run_minute, search_place, set_device_location,
    tap_boundary_corners, wait_for_map_to_settle,
)

sys.dont_write_bytecode = True


def load_locators_once(self, request):
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    locators_path = os.path.join(project_root, "locators", "regular_client.json")
    print(f"Loading locators from: {locators_path}")
    with open(locators_path, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()
    raw = re.sub(r"\\u(?![0-9a-fA-F]{4})", r"\\\\u", raw)
    xpaths = json.loads(raw)

    # ── locator-type sources ────────────────────────────────────────────────
    # Priority when resolving a single value per key: xpath_locators (most
    # complete) > accessibility_ids > element_ids.
    accessibility_ids = xpaths.get("accessibility_ids", {})
    element_ids = xpaths.get("element_ids", {})
    xpath_locators = xpaths.get("xpath_locators", {})

    def resolve(screen: str, key: str):
        """Return the first available locator for `key` on `screen`."""
        return (
            xpath_locators.get(screen, {}).get(key)
            or accessibility_ids.get(screen, {}).get(key)
            or element_ids.get(screen, {}).get(key)
        )

    # ── dashboard screen ─────────────────────────────────────────────────────
    request.cls.add_button_dashboard_xpath = resolve("dashboard_screen", "add_button_dashboard")
    request.cls.add_new_farmer_option_xpath = resolve("dashboard_screen", "add_new_farmer_option")
    request.cls.only_add_farmer_button_xpath = resolve("dashboard_screen", "only_add_farmer_button")
    request.cls.only_add_farm_button_xpath = resolve("dashboard_screen", "back_arrow_icon")
    request.cls.back_arrow_icon_xpath = resolve("dashboard_screen", "back_arrow_icon")  

    # ── add farmer screen ────────────────────────────────────────────────────
    request.cls.add_farmer_name_xpath = resolve("add_farmer_screen", "add_farmer_name")
    request.cls.add_farmer_phone_xpath = resolve("add_farmer_screen", "add_farmer_phone")
    request.cls.business_unit_dropdown_xpath = resolve("add_farmer_screen", "business_unit_dropdown")
    request.cls.search_business_unit_xpath = resolve("add_farmer_screen", "search_business_unit")
    request.cls.field_agent_dropdown_xpath = resolve("add_farmer_screen", "field_agent_dropdown")
    request.cls.field_agent_dropdown_item_xpath = resolve("add_farmer_screen", "field_agent_dropdown_item")
    request.cls.submit_button_add_farmer_xpath = resolve("add_farmer_screen", "submit_button_add_farmer")
    request.cls.cancel_button_add_farmer_xpath = resolve("add_farmer_screen", "cancel_button_add_farmer")

    # ── add farm screen ──────────────────────────────────────────────────────
    request.cls.farm_name_input_xpath = resolve("add_farm_screen", "farm_name_input")
    request.cls.acreage_input_xpath = resolve("add_farm_screen", "acreage_input")
    request.cls.land_unit_input_xpath = resolve("add_farm_screen", "land_unit_input")
    request.cls.submit_button_add_farm_xpath = resolve("add_farm_screen", "submit_button")
    request.cls.cancel_button_add_farm_xpath = resolve("add_farm_screen", "cancel_button")

    # ── add crop screen ──────────────────────────────────────────────────────
    request.cls.crop_name_dropdown_xpath = resolve("add_crop_screen", "crop_name_dropdown")
    request.cls.perennial_crop_name_item_xpath = resolve("add_crop_screen", "perennial_crop_name_item")
    request.cls.seasonal_crop_name_item_xpath = resolve("add_crop_screen", "seasonal_crop_name_item")
    request.cls.short_duration_button_xpath = resolve("add_crop_screen", "short_duration_button")
    request.cls.long_duration_button_xpath = resolve("add_crop_screen", "long_duration_button")
    request.cls.medium_duration_button_xpath = resolve("add_crop_screen", "medium_duration_button")
    request.cls.direct_sowing_button_xpath = resolve("add_crop_screen", "direct_sowing_button")
    request.cls.transplanted_btn_xpath = resolve("add_crop_screen", "transplanted_button")
    request.cls.submit_crop_button_xpath = resolve("add_crop_screen", "submit_crop_button")
    request.cls.sowing_date_xpath = resolve("add_crop_screen", "sowing_date")
    request.cls.calendar_ok_button_xpath = resolve("add_crop_screen", "calendar_ok_button")
    request.cls.transplanted_date_input_xpath = resolve("add_crop_screen", "transplanted_date")
    request.cls.plantation_date_xpath = resolve("add_crop_screen", "plantation_date")
    request.cls.inter_crop_name_dropdown_xpath = resolve("add_crop_screen", "inter_crop_name_dropdown")
    request.cls.inter_crop_name_item_xpath = resolve("add_crop_screen", "inter_crop_name")
    request.cls.inter_crop_short_duration_button_xpath = resolve("add_crop_screen", "inter_crop_short_duration_button")
    request.cls.inter_crop_sowing_date_xpath = resolve("add_crop_screen", "inter_crop_sowing_date")
    request.cls.inter_crop_name_search_input_xpath = resolve("add_crop_screen", "inter_crop_search_input")
    request.cls.crop_name_search_input_xpath = resolve("add_crop_screen", "crop_search_input")
    request.cls.skip_button_xpath = resolve("add_crop_screen", "skip_crop_button")


    # ─────── draw boundary screen ─────────────────────────────────────────────────────────────────────
    request.cls.save_boundary_button_xpath = resolve("draw_boundary_screen", "save_boundary_button")
    request.cls.draw_boundary_button_xpath = resolve("draw_boundary_screen", "draw_boundary_button")
    request.cls.search_input_xpath = resolve("draw_boundary_screen", "search-input")
    request.cls.search_result_xpath = resolve("draw_boundary_screen", "search-result")

    # ── navigation ───────────────────────────────────────────────────────────
    request.cls.dashboard_tab_xpath = resolve("navigation_screen", "bottom_dashboard")
    request.cls.farmer_tab_xpath = resolve("navigation_screen", "bottom_farmer")
    request.cls.crops_tab_xpath = resolve("navigation_screen", "bottom_crops")
    request.cls.active_tab_xpath = resolve("farmer_filter_screen", "active_tab")
    request.cls.pending_tab_xpath = resolve("farmer_filter_screen", "pending_tab")
    request.cls.historical_tab_xpath = resolve("farmer_filter_screen", "historical_tab")
    request.cls.farmer_search_input_xpath = resolve("farmer_filter_screen", "search_input")
    request.cls.year_filter_xpath = resolve("farmer_filter_screen", "year_filter")
    request.cls.season_filter_xpath = resolve("farmer_filter_screen", "season_filter")
    request.cls.business_unit_filter_xpath = resolve("farmer_filter_screen", "business_unit_filter")
    request.cls.location_filter_xpath = resolve("farmer_filter_screen", "location_filter")
    request.cls.role_filter_xpath = resolve("farmer_filter_screen", "role_filter")
    request.cls.crop_filter_xpath = resolve("farmer_filter_screen", "crop_filter")
    request.cls.filter_apply_xpath = resolve("farmer_filter_screen", "apply")
    request.cls.filter_search_xpath = resolve("farmer_filter_screen", "search")
    request.cls.clear_all_filters_xpath = resolve("farmer_filter_screen", "clear_all")
    request.cls.reset_filters_xpath = resolve("farmer_filter_screen", "reset")

    # ── pending farms and three-dot menus ───────────────────────────────────
    request.cls.hamburger_menu_xpath = resolve("navigation_screen", "hamburger_menu")
    request.cls.pending_farms_tab_xpath = resolve("pending_farms_screen", "pending_farms_tab")
    request.cls.type_dropdown_xpath = resolve("pending_farms_screen", "type_dropdown")
    request.cls.only_farms_xpath = resolve("pending_farms_screen", "only_farms")
    request.cls.farms_with_no_crops_xpath = resolve("pending_farms_screen", "farms_with_no_crops")
    request.cls.farms_with_no_boundary_xpath = resolve("pending_farms_screen", "farms_with_no_boundary")
    request.cls.three_dots_xpath = resolve("three_dot_menu", "three_dots")
    request.cls.Overview_xpath = resolve("three_dot_menu", "overview")
    request.cls.edit_farm_xpath = resolve("three_dot_menu", "edit_farm")
    request.cls.delete_farm_xpath = resolve("three_dot_menu", "delete_farm")
    request.cls.edit_crop_xpath = resolve("three_dot_menu", "edit_crop")
    request.cls.delete_crop_xpath = resolve("three_dot_menu", "delete_crop")
    request.cls.add_crop_xpath = resolve("three_dot_menu", "add_crop")
    request.cls.add_boundary_xpath = resolve("three_dot_menu", "add_boundary")
    request.cls.edit_boundary_xpath = resolve("three_dot_menu", "edit_boundary")

# ===========================================================================
# TestOnboarding class — kept for backward compatibility
# ===========================================================================
@allure.epic("Onboarding Flow")
@allure.feature("Authentication")
class TestOnboarding:
    @pytest.fixture(scope="class", autouse=True)
    def _load_locators_once(request):
        """Delegates to the shared standalone loader."""
        load_locators_once(request.cls, request)


# ===========================================================================
# Page-action helpers
# ===========================================================================

def dashboard_tab(driver, obj, test_flow_steps):
    with allure.step("Open Dashboard tab"):
        if not smart_click(driver, "Dashboard tab", obj.dashboard_tab_xpath, "Dashboard"):
            pytest.fail("Could not find or click the Dashboard tab.")
        test_flow_steps.append({"step": "Open Dashboard tab", "status": "Success"})


def farmer_tab(driver, obj, test_flow_steps):
    with allure.step("Open Farmer tab"):
        if not smart_click(driver, "Farmer tab", obj.farmer_tab_xpath, "Farmer"):
            pytest.fail("Could not find or click the Farmer tab.")
        test_flow_steps.append({"step": "Open Farmer tab", "status": "Success"})


def crops_tab(driver, obj, test_flow_steps):
    with allure.step("Open Crops tab"):
        if not smart_click(driver, "Crops tab", obj.crops_tab_xpath, "Crops"):
            pytest.fail("Could not find or click the Crops tab.")
        test_flow_steps.append({"step": "Open Crops tab", "status": "Success"})


def active_tab(driver, obj, test_flow_steps):
    with allure.step("Open Active tab"):
        if not smart_click(driver, "Active tab", obj.active_tab_xpath, "Active"):
            pytest.fail("Could not find or click the Active tab.")
        test_flow_steps.append({"step": "Open Active tab", "status": "Success"})


def pending_tab(driver, obj, test_flow_steps):
    with allure.step("Open Pending tab"):
        if not smart_click(driver, "Pending tab", obj.pending_tab_xpath, "Pending"):
            pytest.fail("Could not find or click the Pending tab.")
        test_flow_steps.append({"step": "Open Pending tab", "status": "Success"})


def historical_tab(driver, obj, test_flow_steps):
    with allure.step("Open Historical tab"):
        if not smart_click(driver, "Historical tab", obj.historical_tab_xpath, "Historical"):
            pytest.fail("Could not find or click the Historical tab.")
        test_flow_steps.append({"step": "Open Historical tab", "status": "Success"})


def farmer_search(driver, obj, test_flow_steps, search_text):
    with allure.step(f"Search farmer: {search_text}"):
        if not set_input_value(
            driver,
            obj.farmer_search_input_xpath,
            search_text,
            element_name="Farmer search input",
        ):
            pytest.fail("Could not enter text in the farmer search field.")
        test_flow_steps.append({"step": f"Search farmer: {search_text}", "status": "Success"})


def open_business_unit_filter(driver, obj, test_flow_steps):
    with allure.step("Open Business Unit filter"):
        if not smart_click(driver, "Business Unit filter", obj.business_unit_filter_xpath, "Business Unit"):
            pytest.fail("Could not find or click the Business Unit filter.")
        test_flow_steps.append({"step": "Open Business Unit filter", "status": "Success"})


def open_location_filter(driver, obj, test_flow_steps):
    with allure.step("Open Location filter"):
        if not smart_click(driver, "Location filter", obj.location_filter_xpath, "Location"):
            pytest.fail("Could not find or click the Location filter.")
        test_flow_steps.append({"step": "Open Location filter", "status": "Success"})


def open_role_filter(driver, obj, test_flow_steps):
    with allure.step("Open Role Level filter"):
        if not smart_click(driver, "Role Level filter", obj.role_filter_xpath, "Role Level"):
            pytest.fail("Could not find or click the Role Level filter.")
        test_flow_steps.append({"step": "Open Role Level filter", "status": "Success"})


def open_crop_filter(driver, obj, test_flow_steps):
    with allure.step("Open Crop filter"):
        if not smart_click(driver, "Crop filter", obj.crop_filter_xpath, "Crop"):
            pytest.fail("Could not find or click the Crop filter.")
        test_flow_steps.append({"step": "Open Crop filter", "status": "Success"})


def open_year_filter(driver, obj, test_flow_steps):
    with allure.step("Open Year filter"):
        if not smart_click(driver, "Year filter", obj.year_filter_xpath, "Year"):
            pytest.fail("Could not find or click the Year filter.")
        test_flow_steps.append({"step": "Open Year filter", "status": "Success"})


def open_season_filter(driver, obj, test_flow_steps):
    with allure.step("Open Season filter"):
        if not smart_click(driver, "Season filter", obj.season_filter_xpath, "Season"):
            pytest.fail("Could not find or click the Season filter.")
        test_flow_steps.append({"step": "Open Season filter", "status": "Success"})


def apply_filter(driver, obj, test_flow_steps):
    with allure.step("Apply filter"):
        if not smart_click(driver, "Apply filter", obj.filter_apply_xpath, "Apply"):
            pytest.fail("Could not find or click Apply.")
        test_flow_steps.append({"step": "Apply filter", "status": "Success"})


def clear_all_filters(driver, obj, test_flow_steps):
    with allure.step("Clear all filters"):
        if not smart_click(driver, "Clear all filters", obj.clear_all_filters_xpath, "Clear"):
            pytest.fail("Could not find or click Clear.")
        test_flow_steps.append({"step": "Clear all filters", "status": "Success"})

# ===========================================================================
# Add Farmer Actions
# ===========================================================================

def add_button(driver, obj, test_flow_steps):
    with allure.step("1. Click Add button"):
        if not smart_click(
            driver, "Add button", obj.add_button_dashboard_xpath, "Add"
        ):
            pytest.fail("Could not find or click the 'Add' button.")
        test_flow_steps.append({"step": "Click Add button", "status": "Success"})

def add_farmer_button(driver, obj, test_flow_steps):
    with allure.step("1. Click Add Farmer button"):
        if not smart_click(
            driver, "Add Farmer button", obj.add_new_farmer_option_xpath, "Add Farmer"
        ):
            pytest.fail("Could not find or click the 'Add Farmer' button.")
        test_flow_steps.append({"step": "Click Add Farmer button", "status": "Success"})

def back_arrow_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click Back Arrow Icon"):
        if not smart_click(
            driver, "Back Arrow Icon", obj.back_arrow_icon_xpath, "Back Arrow"
        ):
            pytest.fail("Could not find or click the 'Back Arrow' icon.")
        test_flow_steps.append({"step": "Enter Farmer Name", "status": "Success"})

def add_farmer_name_input(driver, obj, test_flow_steps):
    with allure.step("1. Enter Farmer Name"):
        if not set_input_value(
            driver, obj.add_farmer_name_xpath, "John Doe", element_name="Farmer Name input"
        ):
            pytest.fail("Could not find or interact with the 'Farmer Name' input field.")
        test_flow_steps.append({"step": "Enter Farmer Name", "status": "Success"})

def add_farmer_phone_input(driver, obj, test_flow_steps):
    with allure.step("1. Enter Farmer Phone"):
        if not set_input_value(
            driver, obj.add_farmer_phone_xpath, generate_mobile_number(), element_name="Farmer Phone input"
        ):
            pytest.fail("Could not find or interact with the 'Farmer Phone' input field.")
        test_flow_steps.append({"step": "Enter Farmer Phone", "status": "Success"})

def field_agent_dropdown(driver, obj, test_flow_steps):
    with allure.step("1. Click Field Agent dropdown"):
        if not smart_click(
            driver, "Field Agent dropdown", obj.field_agent_dropdown_xpath, "Field Agent"
        ):
            pytest.fail("Could not find or click the 'Field Agent' dropdown.")
        test_flow_steps.append({"step": "Click Field Agent dropdown", "status": "Success"})

def field_agent_dropdown_item(driver, obj, test_flow_steps):
    with allure.step("1. Select Field Agent"):
        if not smart_click(
            driver, "Field Agent dropdown item", obj.field_agent_dropdown_item_xpath, "Pramod FA"
        ):
            pytest.fail("Could not find or click the 'Pramod FA' option in the 'Field Agent' dropdown.")
        test_flow_steps.append({"step": "Select Field Agent", "status": "Success"})

def submit_button_add_farmer(driver, obj, test_flow_steps):
    with allure.step("1. Click Submit button on Add Farmer screen"):
        if not smart_click(
            driver, "Submit button on Add Farmer screen", obj.submit_button_add_farmer_xpath, "Submit"
        ):
            pytest.fail("Could not find or click the 'Submit' button on the 'Add Farmer' screen.")
        test_flow_steps.append({"step": "Click Submit button on Add Farmer screen", "status": "Success"})

# ===========================================================================
# Add Farm Actions
# ===========================================================================
def submit_button_add_farm(driver, obj, test_flow_steps):
    with allure.step("1. Click Submit button on Add Farm screen"):
        if not smart_click(
            driver, "Submit button on Add Farm screen", obj.submit_button_add_farm_xpath, "Submit"
        ):
            pytest.fail("Could not find or click the 'Submit' button on the 'Add Farm' screen.")
        test_flow_steps.append({"step": "Click Submit button on Add Farm screen", "status": "Success"})

# ===========================================================================
# Add Crop Actions
# ===========================================================================

def crop_name_dropdown(driver, obj, test_flow_steps):
    with allure.step("4. Click Crop Name dropdown"):
        if not smart_click(
            driver, "Crop name dropdown", obj.crop_name_dropdown_xpath, "Select Crop Name"
        ):
            pytest.fail("Could not find or click the 'Crop name dropdown' field.")
        test_flow_steps.append({"step": "Click crop name dropdown", "status": "Success"})

def inter_crop_name_dropdown(driver, obj, test_flow_steps):
    with allure.step("4. Click Inter-Crop Name dropdown"):
        if not smart_click(
            driver, "Inter-Crop name dropdown", obj.inter_crop_name_dropdown_xpath, "Select Inter-Crop Name"
        ):
            pytest.fail("Could not find or click the 'Inter-Crop name dropdown' field.")
        test_flow_steps.append({"step": "Click inter-crop name dropdown", "status": "Success"})

def perennial_crop_name_item(driver, obj, test_flow_steps):
    with allure.step("5. Select perennial crop from dropdown"):
        # Scrolls the open list until the crop is found: element tree first, then OCR.
        if not scroll_and_click_text(driver, "crop dropdown", "Arecanut", xpath=obj.perennial_crop_name_item_xpath):
            pytest.fail("Could not find 'Arecanut' in the crop list.")
        test_flow_steps.append({"step": "Click Crop Name item", "status": "Success"})

def seasonal_crop_name_item(driver, obj, test_flow_steps, crop_name="Paddy"):
    with allure.step("5. Select seasonal crop from dropdown"):
        # Scrolls the open list until the crop is found: element tree first, then OCR.
        if not scroll_and_click_text(driver, "crop dropdown", crop_name, xpath=obj.seasonal_crop_name_item_xpath):
            pytest.fail(f"Could not find '{crop_name}' in the crop list.")
        test_flow_steps.append({"step": "Click Crop Name item", "status": "Success"})

def transplanted_btn(driver, obj, test_flow_steps):
    with allure.step("1. Click Transplanted button"):
        if not smart_click(
            driver, "Transplanted button", obj.transplanted_btn_xpath, "Transplanted"
        ):
            pytest.fail("Could not find or click the 'Transplanted' button.")
        test_flow_steps.append({"step": "Click Transplanted button", "status": "Success"})

def inter_crop_name_item(driver, obj, test_flow_steps):
    with allure.step("5. Select inter-crop from dropdown"):
        # Scrolls the open list until the crop is found: element tree first, then OCR.
        if not scroll_and_click_text(driver, "inter-crop dropdown", "Bengal Gram", xpath=obj.inter_crop_name_item_xpath):
            pytest.fail("Could not find 'Bengal Gram' in the inter-crop list.")
        test_flow_steps.append({"step": "Click Inter-Crop Name item", "status": "Success"})

def crop_name_search_input(driver, obj, test_flow_steps, crop_name="Paddy"):
    with allure.step("1. Enter Crop Name"):
        if not set_input_value(
            driver, obj.crop_name_search_input_xpath, crop_name, element_name="Crop Name input"
        ):
            pytest.fail("Could not find or interact with the 'Crop Name' input field.")
        test_flow_steps.append({"step": "Enter Crop Name", "status": "Success"})

def inter_crop_name_search_input(driver, obj, test_flow_steps):
    with allure.step("1. Enter Inter-Crop Name"):
        if not set_input_value(
            driver, obj.inter_crop_name_search_input_xpath, "Bengal Gram", element_name="Inter-Crop Name search input"
        ):
            pytest.fail("Could not find or interact with the 'Inter-Crop Name search' input field.")
        test_flow_steps.append({"step": "Enter Inter-Crop Name search", "status": "Success"})

def plantation_date(driver, obj, test_flow_steps):
    with allure.step("6. Click Plantation Date input"):
        if not smart_click(
            driver,
            "Plantation date input",
            obj.plantation_date_xpath,
            "Plantation date input",
        ):
            pytest.fail("Could not find or click the 'Plantation date input' field.")
        test_flow_steps.append(
            {"step": "Click plantation date input", "status": "Success"}
        )

def transplanted_date_inp(driver, obj, test_flow_steps):
    with allure.step("7. Click Transplanted Date input"):
        if not smart_click(
            driver,
            "Transplanted date input",
            obj.transplanted_date_input_xpath,
            "Transplanted date input",
        ):
            pytest.fail("Could not find or click the 'Transplanted date input' field.")
        test_flow_steps.append(
            {"step": "Click transplanted date input", "status": "Success"}
        )

def sowing_date_input(driver, obj, test_flow_steps):
    with allure.step("8. Click Sowing Date input"):
        if not smart_click(
            driver,
            "Sowing date input",
            obj.sowing_date_input_xpath,
            "Sowing date input",
        ):
            pytest.fail("Could not find or click the 'Sowing date input' field.")
        test_flow_steps.append({"step": "Click sowing date input", "status": "Success"})

def inter_crop_sowing_date_input(driver, obj, test_flow_steps):
    with allure.step("8. Click Inter-Crop Sowing Date input"):
        # Found by its on-screen label at every scroll position, and tapped until the
        # date picker opens (calendar_ok_button then picks the date).
        if not open_date_picker(
            driver,
            "Inter-Crop Sowing date input",
            "Inter-Crop Sowing Date",
            xpath=obj.inter_crop_sowing_date_xpath,
            picker_xpath=obj.calendar_ok_button_xpath,
        ):
            pytest.fail("Could not find or open the 'Inter-Crop Sowing Date' field.")
        test_flow_steps.append({"step": "Click inter-crop sowing date input", "status": "Success"})

def inter_crop_short_duration_button(driver, obj, test_flow_steps):
    with allure.step("8. Click Inter-Crop Short Duration button"):
        if not smart_click(
            driver,
            "Inter-Crop Short Duration button",
            obj.inter_crop_short_duration_button_xpath,
            "Inter-Crop Short Duration button",
        ):
            pytest.fail("Could not find or click the 'Inter-Crop Short Duration button' field.")
        test_flow_steps.append({"step": "Click inter-crop short duration button", "status": "Success"})

def short_duration_button(driver, obj, test_flow_steps):
    with allure.step("8. Click Short Duration button"):
        if not smart_click(
            driver,
            "Short Duration button",
            obj.short_duration_button_xpath,
            "Short Duration button",
        ):
            pytest.fail("Could not find or click the 'Short Duration button' field.")
        test_flow_steps.append({"step": "Click short duration button", "status": "Success"})

def calendar_ok_button(driver, obj, test_flow_steps):
    with allure.step("9. Click OK on calendar"):
        if not smart_click(driver, "OK button on calendar", obj.calendar_ok_button_xpath, "OK"):
            pytest.fail("Could not find or click the 'OK' button.")
        test_flow_steps.append(
            {"step": "Click OK button on calendar", "status": "Success"}
        )


def submit_crop_button(driver, obj, test_flow_steps):
    with allure.step("10. Click Submit Crop button"):
        if not smart_click(
            driver, "Submit crop", obj.submit_crop_button_xpath, "Submit"
        ):
            pytest.fail("Could not find or click the 'Submit crop' button.")
        test_flow_steps.append({"step": "Click Submit crop", "status": "Success"})


def update_crop(driver, obj, test_flow_steps):
    with allure.step("11. Click Update Crop button"):
        if not smart_click(
            driver, "Update crop", obj.update_crop_button_xpath, "Update"
        ):
            pytest.fail("Could not find or click the 'Update crop' button.")
        test_flow_steps.append({"step": "Click Update crop", "status": "Success"})


def skip_crop(driver, obj, test_flow_steps):
    with allure.step("11. Click Skip to skip crop addition"):
        if not smart_click(driver, "Skip crop addition", obj.skip_button_xpath, "Skip"):
            pytest.fail("Could not find or click the 'Skip' button.")
        test_flow_steps.append(
            {"step": "Click Skip button to skip crop addition", "status": "Success"}
        )


def cancel_button(driver, obj, test_flow_steps):
    with allure.step("12. Click Cancel to cancel crop addition/editing"):
        if not smart_click(
            driver, "Cancel crop addition/editing", obj.cancel_button_xpath, "Cancel"
        ):
            pytest.fail("Could not find or click the 'Cancel' button.")
        test_flow_steps.append(
            {
                "step": "Click Cancel button to cancel crop addition/editing",
                "status": "Success",
            }
        )

# ============================================
#              boundary Actions
# ============================================

# Where boundaries are drawn. Each run mocks the device GPS to its own cell of a
# test area: cells 1 km apart in a spiral around TEST_AREA_CENTER (10 rings = 441
# cells). Use an area agreed for test farms, away from real ones.
TEST_AREA_CENTER = (17.3100, 78.1400)   # farmland near Chevella, Telangana
TEST_AREA_CELL_M = 1000
TEST_AREA_RINGS = 10
# Fallback when the app doesn't take the mocked GPS: places to search for by name
# (the search box doesn't accept coordinates). Each run starts at a different one.
FALLBACK_PLACES = [
    "Medak", "Siddipet", "Sangareddy", "Kamareddy", "Vikarabad", "Jangaon",
    "Nalgonda", "Suryapet", "Mahabubnagar", "Nizamabad", "Karimnagar", "Khammam",
]


def set_run_location(driver, obj, test_flow_steps):
    """Mock the device GPS at this run's test-area cell, before the map opens there."""
    with allure.step("0. Set this run's device location (mock GPS)"):
        obj.location_cells = cells_for_run(TEST_AREA_RINGS)
        lat, lng = cell_location(TEST_AREA_CENTER, obj.location_cells[0], TEST_AREA_CELL_M)
        obj.mock_location_set = set_device_location(driver, lat, lng)
        # Not fatal: the boundary step falls back to searching a place by name.
        test_flow_steps.append({"step": f"Set device location to {lat}, {lng}",
                                "status": "Success" if obj.mock_location_set else "Skipped"})


def _free_spot_for_boundary(driver, obj, box, max_places=3):
    """Ground with no existing boundary around `box` (the new boundary's area on
    screen): this run's mocked cell, then the fallback places. Returns how it was
    reached, or None."""
    cell = (getattr(obj, "location_cells", None) or cells_for_run(TEST_AREA_RINGS))[0]
    lat, lng = cell_location(TEST_AREA_CENTER, cell, TEST_AREA_CELL_M)
    if not getattr(obj, "mock_location_set", False):
        set_device_location(driver, lat, lng)              # 1. a known mock location
    wait_for_map_to_settle(driver, box)                    # 2. wait for the map
    found = boundary_pixels(driver, box)                   # 3. boundary-colour check
    if found <= BOUNDARY_PX_ALLOWED:
        return {"method": "mock GPS", "cell": cell, "latitude": lat, "longitude": lng,
                "boundary_px_before": found}
    print(f"[location] cell {cell} ({lat}, {lng}) already has a boundary ({found} px)")

    start = run_minute() % len(FALLBACK_PLACES)            # 6. fallback searches
    for place in (FALLBACK_PLACES[start:] + FALLBACK_PLACES[:start])[:max_places]:
        if not search_place(driver, obj.search_input_xpath, place):
            continue
        wait_for_map_to_settle(driver, box)
        found = boundary_pixels(driver, box)
        if found <= BOUNDARY_PX_ALLOWED:
            return {"method": "place search", "place": place, "boundary_px_before": found}
        print(f"[location] {place} already has a boundary there ({found} px); trying the next place")
    return None


def draw_boundary_buton_on_modal(driver, obj, test_flow_steps):
    with allure.step("14. Click draw on map button on modal"):
        if not smart_click(
            driver, "draw on map button", obj.draw_boundary_button_xpath, "Draw boundary"
        ):
            pytest.fail("Could not find or click the 'Draw boundary' button.")
        test_flow_steps.append({"step": "Click Draw boundary", "status": "Success"})

def search_input(driver, obj, test_flow_steps):
    with allure.step("1. Enter location in search input"):
        if not set_input_value(
            driver, obj.search_input_xpath, "Medak", element_name="Search input"
        ):
            pytest.fail("Could not find or interact with the 'Search input' field.")
        test_flow_steps.append({"step": "Enter location", "status": "Success"})

def search_result(driver, obj, test_flow_steps):
    with allure.step("14. Click search result"):
        if not smart_click(
            driver, "search result", obj.search_result_xpath, "Search result"
        ):
            pytest.fail("Could not find or click the 'Search result' button.")
        test_flow_steps.append({"step": "Click Search result", "status": "Success"})

def save_boundary_button(driver, obj, test_flow_steps):
    with allure.step("14. Click save boundary button"):
        if not smart_click(
            driver, "save boundary button", obj.save_boundary_button_xpath, "Save boundary"
        ):
            pytest.fail("Could not find or click the 'Save boundary' button.")
        test_flow_steps.append({"step": "Click Save boundary", "status": "Success"})


# def draw_boundary_on_map(driver, obj, test_flow_steps):
#     """Set a known location, wait for the map, check the ground is free, then tap
#     the 4 corners around the map's centre and close the polygon."""
#     with allure.step("36. Draw boundary polygon on map"):
#         corners = boundary_corners(driver)                  # 4. relative to the map
#         xs, ys = [x for x, _ in corners], [y for _, y in corners]
#         box = (min(xs), min(ys), max(xs), max(ys))
#         spot = _free_spot_for_boundary(driver, obj, box)     # 1, 2, 3 and 6
#         if spot is None:
#             pytest.fail("No free spot for the boundary: this run's mocked location and the "
#                         "fallback places all show existing boundaries.")
#         before = area_snapshot(driver, box)
#         tap_boundary_corners(driver, corners)                # 5. tap and close
#         spot["press_ms"] = PRESS_MS
#         if not area_changed(before, area_snapshot(driver, box)):
#             # Nothing appeared. The press length decides whether the map sees a tap
#             # (which adds a vertex) or a long press (which doesn't), so try the other.
#             print(f"[boundary] nothing was drawn with a {PRESS_MS} ms press; "
#                   f"trying again with {RETRY_PRESS_MS} ms")
#             tap_boundary_corners(driver, corners, press_ms=RETRY_PRESS_MS)
#             spot["press_ms"] = RETRY_PRESS_MS
#             if not area_changed(before, area_snapshot(driver, box)):
#                 pytest.fail(f"The taps drew nothing on the map: a {PRESS_MS} ms press and a "
#                             f"{RETRY_PRESS_MS} ms tap both left {corners} unchanged. Check the app is "
#                             "still on screen (see the 'Crash Logs' attachment) and that drawing mode is on.")
#         spot["boundary_px_after"] = boundary_pixels(driver, box)
#         allure.attach(json.dumps(spot, indent=2), name="Boundary location",
#                       attachment_type=allure.attachment_type.JSON)
#         test_flow_steps.append({"step": f"Draw Boundary on Map ({spot['method']})", "status": "Success"})

def _map_area(driver, box):
    """The boundary's area on screen, to compare before and after tapping."""
    screen = Image.open(io.BytesIO(driver.get_screenshot_as_png())).convert("RGB")
    return screen.crop(box)


def _area_changed(before, after, threshold=0.01):
    """True when more than `threshold` of the area's pixels changed."""
    if before.size != after.size:
        return True
    diff = ImageChops.difference(before, after).convert("L")
    changed = sum(count for value, count in enumerate(diff.histogram()) if value > 40)
    return changed > threshold * before.size[0] * before.size[1]


def draw_boundary_on_map(driver, obj, test_flow_steps):
    with allure.step("16. Draw boundary polygon on map"):
        time.sleep(15)  # Wait for map to fully load

        # The map covers only part of the screen — on a 720x1600 phone it ends at
        # x=687 — so the old x=690 corners landed on the card's border beside the
        # map and drew nothing. These are shares of the screen, inside the map and
        # clear of the search box, the side buttons, the compass and the logo.
        size = driver.get_window_size()
        left, right = int(size["width"] * 0.30), int(size["width"] * 0.70)
        top, bottom = int(size["height"] * 0.48), int(size["height"] * 0.62)
        coordinates = [
            (left, top),      # Top-left corner
            (right, top),     # Top-right corner
            (right, bottom),  # Bottom-right corner
            (left, bottom),   # Bottom-left corner
            (left, top),      # Close the polygon (first point)
            (left, top),      # Confirm close
        ]

        before = _map_area(driver, (left, top, right, bottom))
        for coord in coordinates:
            # 100 ms is a tap, which is what adds a vertex; the old 1000 ms press
            # was a long press, which the map ignores. The gap matters too: Google
            # Maps drops a tap when another follows within about 300 ms.
            driver.tap([coord], 100)
            time.sleep(1)

        # Only report success if the taps actually drew something.
        if driver.current_package != (driver.capabilities or {}).get("appPackage"):
            pytest.fail("The app is not on screen any more: it crashed before the boundary was "
                        "drawn (see the 'Crash Logs' attachment).")
        if not _area_changed(before, _map_area(driver, (left, top, right, bottom))):
            pytest.fail(f"The boundary was not drawn: tapping {coordinates[:4]} left the map "
                        "unchanged. Check that the points are on the map and drawing mode is on.")
        test_flow_steps.append({"step": "Draw Boundary on Map", "status": "Success"})

        
def save_approve_boundary(driver, obj, test_flow_steps):
    with allure.step("14. Click Save boundary"):
        if not smart_click(
            driver, "Save and approve boundary", obj.save_approve_button_xpath, "Save boundary"
        ):
            pytest.fail("Could not find or click the 'Save boundary' button.")
        test_flow_steps.append({"step": "Click Save boundary", "status": "Success"})

def android_back(driver, obj, test_flow_steps):
    with allure.step("Android back"):
        time.sleep(10)
        if not android_back_func(driver):
            pytest.fail("Failed Android back")
        test_flow_steps.append({"step": "Android back", "status": "Success"})


def three_dots_menu(driver, obj, test_flow_steps):
    with allure.step("14. Click Three Dots menu on farm card"):
        if not smart_click(
            driver, "Three dots menu", obj.three_dots_xpath, "Three dots menu"
        ):
            pytest.fail("Could not find or click the 'Three dots' menu.")
        test_flow_steps.append({"step": "Click three dots menu", "status": "Success"})

def hamburger_menu(driver, obj, test_flow_steps):
    with allure.step("16. Click Hamburger menu"):
        if not smart_click(driver, "Hamburger menu", obj.hamburger_menu_xpath):
            print("hamburger_menu_xpath =", obj.hamburger_menu_xpath)
            pytest.fail("Could not find or click the 'Hamburger' menu.")
        test_flow_steps.append({"step": "Click Hamburger menu", "status": "Success"})


def pending_farms_tab(driver, obj, test_flow_steps):
    with allure.step("17. Navigate to Pending Farms tab"):
        if not smart_click(
            driver, "Pending Farms tab", obj.pending_farms_tab_xpath, "Pending Farms"
        ):
            pytest.fail("Could not find or click the 'Pending Farms' tab.")
        test_flow_steps.append({"step": "Click Pending Farms tab", "status": "Success"})


def type_dropdown(driver, obj, test_flow_steps):
    with allure.step("18. Click Type dropdown in Pending Farms"):
        if not smart_click(
            driver, "Type dropdown", obj.type_dropdown_xpath, "Type dropdown"
        ):
            pytest.fail("Could not find or click the 'Type' dropdown in Pending Farms.")
        test_flow_steps.append(
            {"step": "Click Type dropdown in Pending Farms", "status": "Success"}
        )


def active_dropdown(driver, obj, test_flow_steps):
    with allure.step("19. Click Active dropdown in Pending Farms"):
        if not smart_click(
            driver, "Active dropdown", obj.active_dropdown_xpath, "Active"
        ):
            pytest.fail(
                "Could not find or click the 'Active' dropdown in Pending Farms."
            )
        test_flow_steps.append(
            {"step": "Click Active dropdown in Pending Farms", "status": "Success"}
        )


def historical_option(driver, obj, test_flow_steps):
    with allure.step("20. Select Historical option in Active dropdown"):
        if not smart_click(
            driver, "Historical option", obj.historical_xpath, "Historical"
        ):
            pytest.fail(
                "Could not find or click the 'Historical' option in Active dropdown."
            )
        test_flow_steps.append(
            {"step": "Click Historical option in Active dropdown", "status": "Success"}
        )


def cross_button(driver, obj, test_flow_steps):
    with allure.step("21. Click Cross button to clear filters in Pending Farms"):
        if not smart_click(
            driver, "Cross button to clear filters", obj.cross_button_xpath, "Cross"
        ):
            pytest.fail("Could not find or click the 'Cross' button to clear filters.")
        test_flow_steps.append(
            {
                "step": "Click Cross button to clear filters in Pending Farms",
                "status": "Success",
            }
        )


def all_dropdown(driver, obj, test_flow_steps):
    with allure.step("22. Click All dropdown in Pending Farms"):
        if not smart_click(driver, "All dropdown", obj.all_dropdown_xpath, "All"):
            pytest.fail("Could not find or click the 'All' dropdown in Pending Farms.")
        test_flow_steps.append(
            {"step": "Click All dropdown in Pending Farms", "status": "Success"}
        )


def only_farms_option(driver, obj, test_flow_steps):
    with allure.step("23. Select Only Farms option in All dropdown"):
        if not smart_click(
            driver, "Only Farms option", obj.only_farms_xpath, "Only Farms"
        ):
            pytest.fail(
                "Could not find or click the 'Only Farms' option in All dropdown."
            )
        test_flow_steps.append(
            {"step": "Click Only Farms option in All dropdown", "status": "Success"}
        )

def all_tab(driver, obj, test_flow_steps):
    with allure.step("24. Click All tab in Pending Farms"):
        if not smart_click(driver, "All tab", obj.all_tab_xpath, "All"):
            pytest.fail("Could not find or click the 'All' tab in Pending Farms.")
        test_flow_steps.append(
            {"step": "Click All tab in Pending Farms", "status": "Success"}
        )

def farm_card_three_dots(driver, obj, test_flow_steps):
    with allure.step("25. Click Three Dots menu on farm card in Pending Farms"):
        if not smart_click(
            driver,
            "Three dots menu on farm card",
            obj.farm_card_three_dots_xpath,
            "Three dots on farm card",
        ):
            pytest.fail("Could not find or click the 'Three dots' menu on a farm card.")
        test_flow_steps.append(
            {
                "step": "Click three dots menu on farm card in Pending Farms",
                "status": "Success",
            }
        )

def pending_farms_three_dots_menu(driver, obj, test_flow_steps):
    with allure.step("25. Click Three Dots menu on farm card in Pending Farms"):
        if not smart_click(
            driver,
            "Three dots menu on farm card",
            obj.three_dots_pending_farms_xpath,
            "Three dots on farm card",
        ):
            pytest.fail("Could not find or click the 'Three dots' menu on a farm card.")
        test_flow_steps.append(
            {
                "step": "Click three dots menu on farm card in Pending Farms",
                "status": "Success",
            }
        )

def farms_with_no_crops_option(driver, obj, test_flow_steps):
    with allure.step("26. Select Farms With No Crops option in Type dropdown"):
        if not smart_click(
            driver,
            "Farms with no crops option",
            obj.farms_with_no_crops_xpath,
            "Farms with no crops",
        ):
            pytest.fail("Could not find or click the 'Farms with no crops' option.")
        test_flow_steps.append(
            {
                "step": "Click Farms with no crops option in Type dropdown",
                "status": "Success",
            }
        )

def farms_with_no_boundary_option(driver, obj, test_flow_steps):
    with allure.step("27. Select Farms With No Boundary option in Type dropdown"):
        if not smart_click(
            driver,
            "Farms with no boundary option",
            obj.farms_with_no_boundary_xpath,
            "Farms with no boundary",
        ):
            pytest.fail("Could not find or click the 'Farms with no boundary' option.")
        test_flow_steps.append(
            {
                "step": "Click Farms with no boundary option in Type dropdown",
                "status": "Success",
            }
        )

# ===========================================================================
# Three Dots Menu Actions
# ===========================================================================
def overview_option(driver, obj, test_flow_steps):
    with allure.step("28. Click Overview option in Three Dots menu"):
        if not smart_click(driver, "Overview option", obj.Overview_xpath, "Overview"):
            pytest.fail(
                "Could not find or click the 'Overview' option in the three dots menu."
            )
        test_flow_steps.append(
            {"step": "Click Overview option in three dots menu", "status": "Success"}
        )

def edit_farm(driver, obj, test_flow_steps):
    with allure.step("29. Click Edit Farm in Three Dots menu"):
        if not smart_click(
            driver, "Edit farm (three dots menu)", obj.edit_farm_xpath, "Edit Farm"
        ):
            pytest.fail(
                "Could not find or click the 'Edit Farm' option in the three dots menu."
            )
        test_flow_steps.append(
            {"step": "Click Edit farm in three dots menu", "status": "Success"}
        )

def delete_farm(driver, obj, test_flow_steps):
    with allure.step("30. Click Delete Farm in Three Dots menu"):
        if not smart_click(
            driver,
            "Delete farm (three dots menu)",
            obj.delete_farm_xpath,
            "Delete Farm",
        ):
            pytest.fail(
                "Could not find or click the 'Delete Farm' option in the three dots menu."
            )
        test_flow_steps.append(
            {"step": "Click Delete farm in three dots menu", "status": "Success"}
        )

def add_crop(driver, obj, test_flow_steps):
    with allure.step("31. Click Add Crop in Three Dots menu"):
        if not smart_click(
            driver, "Add crop (three dots menu)", obj.add_crop_xpath, "Add Crop"
        ):
            pytest.fail(
                "Could not find or click the 'Add Crop' option in the three dots menu."
            )
        test_flow_steps.append(
            {"step": "Click Add crop in three dots menu", "status": "Success"}
        )

def edit_crop(driver, obj, test_flow_steps):
    with allure.step("32. Click Edit Crop in Three Dots menu"):
        if not smart_click(
            driver, "Edit crop (three dots menu)", obj.edit_crop_xpath, "Edit Crop"
        ):
            pytest.fail(
                "Could not find or click the 'Edit Crop' option in the three dots menu."
            )
        test_flow_steps.append(
            {"step": "Click Edit crop in three dots menu", "status": "Success"}
        )

def delete_crop(driver, obj, test_flow_steps):
    with allure.step("33. Click Delete Crop in Three Dots menu"):
        if not smart_click(
            driver,
            "Delete crop (three dots menu)",
            obj.delete_crop_xpath,
            "Delete Crop",
        ):
            pytest.fail(
                "Could not find or click the 'Delete Crop' option in the three dots menu."
            )
        test_flow_steps.append(
            {"step": "Click Delete crop in three dots menu", "status": "Success"}
        )

def add_boundary_from_three_dots(driver, obj, test_flow_steps):
    with allure.step("34. Click Add Boundary in Three Dots menu"):
        if not smart_click(
            driver, "Add Boundary option", obj.add_boundary_xpath, "Add Boundary"
        ):
            pytest.fail(
                "Could not find or click the 'Add Boundary' option in the three dots menu."
            )
        test_flow_steps.append(
            {
                "step": "Click Add Boundary option in three dots menu",
                "status": "Success",
            }
        )

def edit_boundary_from_three_dots(driver, obj, test_flow_steps):
    with allure.step("35. Click Edit Boundary in Three Dots menu"):
        if not smart_click(
            driver, "Edit Boundary option", obj.edit_boundary_xpath, "Edit Boundary"
        ):
            pytest.fail(
                "Could not find or click the 'Edit Boundary' option in the three dots menu."
            )
        test_flow_steps.append(
            {
                "step": "Click Edit Boundary option in three dots menu",
                "status": "Success",
            }
        )
