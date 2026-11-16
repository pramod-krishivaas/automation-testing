import time
import allure
import pytest
import io
import json
import os
import re
import sys

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import WebDriverException, NoSuchElementException
from tests.utils.wait_utils import open_date_picker, smart_click, scroll_and_click_text, wait_until_displayed
from utils.ui_actions import set_input_value

sys.dont_write_bytecode = True

def load_locators_once(self, request):
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    locators_path = os.path.join(project_root, "locators", "pop_updates.json")
    print(f"Loading locators from: {locators_path}")
    with open(locators_path, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()
    raw = re.sub(r"\\u(?![0-9a-fA-F]{4})", r"\\\\u", raw)
    locators = json.loads(raw)

    # ── locator-type sources (flat: key -> locator) ─────────────────────────
    # Priority when resolving a single value per key: xpath_locators (most
    # complete) > accessibility_ids > element_ids.
    accessibility_ids = locators.get("accessibility_ids", {})
    element_ids = locators.get("element_ids", {})
    xpath_locators = locators.get("xpath_locators", {})

    def resolve(key: str):
        """Return the first available locator for `key`, or raise if missing."""
        value = (
            xpath_locators.get(key)
            or accessibility_ids.get(key)
            or element_ids.get(key)
        )
        if not value:
            raise KeyError(f"Locator '{key}' not found in {locators_path}")
        return value
    
    request.cls.farmer_list_tab_xpath = resolve("farmer_list_tab")
    request.cls.farmer_xpath = resolve("farmer")
    request.cls.farm_card_xpath = resolve("regular_fa_farm_card")
    request.cls.camera_icon_xpath = resolve("camera_icon")
    request.cls.three_dots_icon_xpath = resolve("three_dots_icon")
    request.cls.profile_btn_xpath = resolve("profile_btn")
    request.cls.pop_update_tab_xpath = resolve("pop_update_tab")
    request.cls.plus_icon_xpath = resolve("plus_icon")
    request.cls.calendar_toggle_xpath = resolve("calendar_toggle")
    request.cls.pop_event_date_xpath = resolve("pop_event_date")
    request.cls.pop_update_button_xpath = resolve("pop_update_button")
    request.cls.image_capture_icon_xpath = resolve("image_capture_icon")
    request.cls.video_capture_icon_xpath = resolve("video_capture_icon")
    request.cls.stop_video_capture_icon_xpath = resolve("stop_video_capture_icon")
    request.cls.audio_capture_icon_xpath = resolve("audio_capture_icon")
    request.cls.audio_stop_icon_xpath = resolve("audio_stop_icon")
    request.cls.image_comment_inp_xpath = resolve("image_comment_inp")
    request.cls.cancel_image_comment_btn_xpath = resolve("cancel_image_comment_btn")
    request.cls.image_save_btn_xpath = resolve("image_save_btn")
    request.cls.general_comment_inp_xpath = resolve("general_comment_inp")
    request.cls.general_remark_audio_capture_icon_xpath = resolve("general_remark_audio_capture_icon")
    request.cls.general_remark_audio_stop_icon_xpath = resolve("general_remark_audio_stop_icon")
    request.cls.cancel_btn_xpath = resolve("cancel_btn")
    request.cls.submit_btn_xpath = resolve("submit_btn")


# ===========================================================================
# TestDiagnosisUpdates class — kept for backward compatibility
# ===========================================================================

@allure.epic("Diagnosis Flow")
@allure.feature("Updates")
class TestDiagnosisUpdates:
    @pytest.fixture(scope="class", autouse=True)
    def _load_locators_once(request):
        """Delegates to the shared standalone loader."""
        load_locators_once(request.cls, request)

def farmer_list_tab(driver, obj, test_flow_steps):
    with allure.step("1. Click farmer list tab"):
        if not smart_click(
            driver, "Farmer list tab", obj.farmer_list_tab_xpath, "Farmer list tab"
        ):
            pytest.fail("Could not find or click the 'Farmer list tab' button.")
        test_flow_steps.append({"step": "Click Farmer list tab", "status": "Success"})

def farmer(driver, obj, test_flow_steps):
    with allure.step("1. Click farmer"):
        if not smart_click(
            driver, "Farmer", obj.farmer_xpath, "Farmer"
        ):
            pytest.fail("Could not find or click the 'Farmer' button.")
        test_flow_steps.append({"step": "Click Farmer", "status": "Success"})

def farm_card(driver, obj, test_flow_steps):
    with allure.step("1. Click farm card"):
        if not smart_click(
            driver, "Farm card", obj.farm_card_xpath, "Farm card"
        ):
            pytest.fail("Could not find or click the 'Farm card' button.")
        test_flow_steps.append({"step": "Click Farm card", "status": "Success"})

def three_dots_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click three dots icon"):
        if not smart_click(
            driver, "three dots icon", obj.three_dots_icon_xpath, "three dots icon"
        ):
            pytest.fail("Could not find or click the 'three dots icon' button.")
        test_flow_steps.append({"step": "Click three dots icon", "status": "Success"})

def profile_btn(driver, obj, test_flow_steps):
    with allure.step("1. Click profile button"):
        if not smart_click(
            driver, "profile button", obj.profile_btn_xpath, "profile button"
        ):
            pytest.fail("Could not find or click the 'Profile' button.")
        test_flow_steps.append({"step": "Click Profile button", "status": "Success"})

def pop_update_tab(driver, obj, test_flow_steps):
    with allure.step("1. Click pop update tab"):
        if not smart_click(
            driver, "pop update tab", obj.pop_update_tab_xpath, "pop update tab"
        ):
            pytest.fail("Could not find or click the 'pop update tab' button.")
        test_flow_steps.append({"step": "Click pop update tab", "status": "Success"})

def plus_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click plus icon"):
        if not smart_click(
            driver, "plus icon", obj.plus_icon_xpath, "plus icon"
        ):
            pytest.fail("Could not find or click the 'plus icon' button.")
        test_flow_steps.append({"step": "Click plus icon", "status": "Success"})

def calendar_toggle(driver, obj, test_flow_steps):
    with allure.step("1. Click calendar toggle"):
        if not smart_click(
            driver, "calendar toggle", obj.calendar_toggle_xpath, "calendar toggle"
        ):
            pytest.fail("Could not find or click the 'calendar toggle' button.")
        test_flow_steps.append({"step": "Click calendar toggle", "status": "Success"})

def pop_event_date(driver, obj, test_flow_steps):
    with allure.step("1. Click pop event date xpath"):
        if not smart_click(
            driver, "pop event date", obj.pop_event_date_xpath, "pop event date"
        ):
            pytest.fail("Could not find or click the 'pop event date' button.")
        test_flow_steps.append({"step": "Click pop event date", "status": "Success"})

def pop_update_button(driver, obj, test_flow_steps):
    with allure.step("1. Click pop update button"):
        if not smart_click(
            driver, "pop update button", obj.pop_update_button_xpath, "pop update button"
        ):
            pytest.fail("Could not find or click the 'pop update button' button.")
        test_flow_steps.append({"step": "Click pop update button", "status": "Success"})

def camera_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click image capture icon"):
        if not smart_click(
            driver, "camera icon", obj.camera_icon_xpath, "camera icon"
        ):
            pytest.fail("Could not find or click the 'camera icon' button.")
        test_flow_steps.append({"step": "Click camera icon", "status": "Success"})

def image_capture_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click image capture icon"):
        if not smart_click(
            driver, "Image capture icon", obj.image_capture_icon_xpath, "Image capture icon"
        ):
            pytest.fail("Could not find or click the 'Image capture icon' button.")
        test_flow_steps.append({"step": "Click Image capture icon", "status": "Success"})

def video_capture_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click video capture icon"):
        if not smart_click(
            driver, "Video capture icon", obj.video_capture_icon_xpath, "Video capture icon"
        ):
            pytest.fail("Could not find or click the 'Video capture icon' button.")
        test_flow_steps.append({"step": "Click Video capture icon", "status": "Success"})

def stop_video_capture_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click stop video capture icon"):
        if not smart_click(
            driver, "Stop video capture icon", obj.stop_video_capture_icon_xpath, "Stop video capture icon"
        ):
            pytest.fail("Could not find or click the 'Stop video capture icon' button.")
        test_flow_steps.append({"step": "Click Stop video capture icon", "status": "Success"})

def audio_capture_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click audio capture icon"):
        if not smart_click(
            driver, "Audio capture icon", obj.audio_capture_icon_xpath, "Audio capture icon"
        ):
            pytest.fail("Could not find or click the 'Audio capture icon' button.")
        test_flow_steps.append({"step": "Click Audio capture icon", "status": "Success"})

def audio_stop_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click audio stop icon"):
        if not smart_click(
            driver, "Audio stop icon", obj.audio_stop_icon_xpath, "Audio stop icon"
        ):
            pytest.fail("Could not find or click the 'Audio stop icon' button.")
        test_flow_steps.append({"step": "Click Audio stop icon", "status": "Success"})

def image_comment_input(driver, obj, test_flow_steps):
    with allure.step("1. Enter Image Comment"):
        if not set_input_value(
            driver, obj.image_comment_inp_xpath, "test comment", element_name="Image Comment input"
        ):
            pytest.fail("Could not find or interact with the 'Image Comment' input field.")
        test_flow_steps.append({"step": "Enter Image Comment", "status": "Success"})

def cancel_image_comment_btn(driver, obj, test_flow_steps):
    with allure.step("1. Click cancel image comment button"):
        if not smart_click(
            driver, "Cancel image comment button", obj.cancel_image_comment_btn_xpath, "Cancel image comment button"
        ):
            pytest.fail("Could not find or click the 'Cancel image comment button' button.")
        test_flow_steps.append({"step": "Click Cancel image comment button", "status": "Success"})

def image_save_btn(driver, obj, test_flow_steps):
    with allure.step("1. Click image save button"):
        if not smart_click(
            driver, "Image save button", obj.image_save_btn_xpath, "Image save button"
        ):
            pytest.fail("Could not find or click the 'Image save button' button.")
        test_flow_steps.append({"step": "Click Image save button", "status": "Success"})

def general_comment_input(driver, obj, test_flow_steps):
    with allure.step("1. Enter General Comment"):
        if not set_input_value(
            driver, obj.general_comment_inp_xpath, "general remark test comment", element_name="General Comment input"
        ):
            pytest.fail("Could not find or interact with the 'General Comment' input field.")
        test_flow_steps.append({"step": "Enter General Comment", "status": "Success"})

def general_remark_audio_capture_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click general remark audio capture icon"):
        if not smart_click(
            driver, "General remark audio capture icon", obj.general_remark_audio_capture_icon_xpath, "General remark audio capture icon"
        ):
            pytest.fail("Could not find or click the 'General remark audio capture icon' button.")
        test_flow_steps.append({"step": "Click General remark audio capture icon", "status": "Success"})

def general_remark_audio_stop_icon(driver, obj, test_flow_steps):
    with allure.step("1. Click general remark audio stop icon"):
        if not smart_click(
            driver, "General remark audio stop icon", obj.general_remark_audio_stop_icon_xpath, "General remark audio stop icon"
        ):
            pytest.fail("Could not find or click the 'General remark audio stop icon' button.")
        test_flow_steps.append({"step": "Click General remark audio stop icon", "status": "Success"})

def cancel_btn(driver, obj, test_flow_steps):
    with allure.step("1. Click cancel button"):
        if not smart_click(
            driver, "Cancel button", obj.cancel_btn_xpath, "Cancel button"
        ):
            pytest.fail("Could not find or click the 'Cancel button' button.")
        test_flow_steps.append({"step": "Click Cancel button", "status": "Success"})

def submit_btn(driver, obj, test_flow_steps):
    with allure.step("1. Click submit button"):
        if not smart_click(
            driver, "Submit button", obj.submit_btn_xpath, "Submit button"
        ):
            pytest.fail("Could not find or click the 'Submit button' button.")
        test_flow_steps.append({"step": "Click Submit button", "status": "Success"})
