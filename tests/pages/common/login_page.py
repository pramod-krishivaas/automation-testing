"""
Shared login page object for the UNIFIED app.

Every role (regular_farmer / regular_client / state_farmer / state_client) goes
through the exact same login screen — one phone number + MPIN/OTP — so this lives
in `pages/common/` and is reused by every role's test suite. Post-login, the app
redirects to a home screen by PRIORITY (state_client > state_farmer >
regular_farmer > regular_client); reaching the *intended* role is handled by
`pages/common/switch_page.py`.
"""
import time
import allure
import pytest
import json
import os
import re
import sys
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.wait_utils import smart_click
from utils.ui_actions import set_input_value
from utils.ui_actions import android_back_func


sys.dont_write_bytecode = True


def login_wait_visible(driver, xpath, timeout=10):
    """Wait for a login/authentication element and return it."""
    if not xpath:
        return None
    try:
        return WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((AppiumBy.XPATH, xpath))
        )
    except Exception:
        return None


def login_text_visible(driver, text, timeout=10):
    """Return True when text or content-desc is visible on the auth screen."""
    if not text:
        return False
    escaped = text.replace('"', "")
    xpath = (
        f"//*[(contains(normalize-space(@text), \"{escaped}\") "
        f"or contains(normalize-space(@content-desc), \"{escaped}\"))]"
    )
    return login_wait_visible(driver, xpath, timeout) is not None


def load_locators_once(self, request):
    """
    Load the unified locator file ONCE per test class and bind:
      • login_screen  → request.cls.<name>_xpath   (flat attributes, as before)
      • switch_control → request.cls.switch_toggle_button_xpath + request.cls.switch_targets
      • home_markers   → request.cls.home_markers   (role -> xpath dict)
    """
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    locators_path = os.path.join(project_root, "locators", "unified_app.json")
    with open(locators_path, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()
    # Guard against lone `\u` sequences that aren't valid JSON unicode escapes.
    raw = re.sub(r'\\u(?![0-9a-fA-F]{4})', r'\\\\u', raw)
    xpaths = json.loads(raw)

    # ── Login screen ────────────────────────────────────────────────
    login = xpaths.get("login_screen", {})
    request.cls.language_next_xpath           = login.get("next_button_language_login")
    request.cls.allow_picture_button_xpath    = login.get("allow_picture_button")
    request.cls.allow_location_button_xpath   = login.get("allow_location_button")
    request.cls.allow_audio_button_xpath      = login.get("allow_audio_button")
    request.cls.allow_notifications_button_xpath = login.get("allow_notifications_button")
    request.cls.phone_number_input_xpath      = login.get("phone_number_input")
    request.cls.phone_number_error_xpath      = login.get("phone_number_error")
    request.cls.next_button_login_xpath       = login.get("next_button_login")
    request.cls.verify_button_login_xpath     = login.get("verify_button_login")
    request.cls.verify_otp_button_xpath       = login.get("verify_otp_button")
    request.cls.otp_input_xpaths              = [
        login.get("otp_input_0"),
        login.get("otp_input_1"),
        login.get("otp_input_2"),
        login.get("otp_input_3"),
    ]
    request.cls.otp_error_xpath               = login.get("otp_error")
    request.cls.change_mobile_number_xpath    = login.get("change_mobile_number")
    request.cls.resend_otp_button_xpath       = login.get("resend_otp_button")
    request.cls.mpin_input_xpath              = login.get("mpin_input")
    request.cls.reset_mpin_button_xpath       = login.get("reset_mpin_button")
    request.cls.signup_button_login_xpath     = login.get("signup_button_login")
    request.cls.skip_and_continue_xpath       = login.get("skip_and_continue_button")
    request.cls.change_mpin_button_xpath      = login.get("change_mpin_button")
    request.cls.set_new_mpin_input_xpath      = login.get("set_new_mpin_input")
    request.cls.confirm_new_mpin_input_xpath  = login.get("confirm_new_mpin_input")
    request.cls.set_mpin_continue_xpath       = login.get("set_mpin_continue_button")
    request.cls.mpin_error_xpath              = login.get("mpin_error")
    request.cls.scan_qr_screen_xpath          = login.get("scan_qr_screen")
    request.cls.qr_scan_frame_xpath           = login.get("qr_scan_frame")
    request.cls.camera_permission_message_xpath = login.get("camera_permission_message")
    request.cls.farmer_name_input_xpath       = login.get("farmer_name_input")
    request.cls.registration_mobile_xpath     = login.get("registration_mobile_input")
    request.cls.register_button_xpath         = login.get("register_button")
    request.cls.register_verify_button_xpath  = login.get("register_verify_button")
    request.cls.mpin_input_0_xpath            = login.get("mpin_input_0")
    request.cls.mpin_input_1_xpath            = login.get("mpin_input_1")
    request.cls.mpin_input_2_xpath            = login.get("mpin_input_2")
    request.cls.mpin_input_3_xpath            = login.get("mpin_input_3")
    request.cls.logout_button_xpath           = login.get("logout_button")
    request.cls.use_another_number_button_xpath = login.get("use_another_number_button")
    request.cls.hamburger_menu_icon_xpath       = login.get("hamburger_menu_icon")
    request.cls.hamburger_menu_icon_2_xpath     = login.get("hamburger_menu_icon_2")
    request.cls.signup_button_modal_xpath       = login.get("signup_button_modal")

    # ── Switch control ──────────────────────────────────────────────
    switch = xpaths.get("switch_control", {})
    request.cls.switch_toggle_button_xpath = switch.get("switch_toggle_button")
    request.cls.switch_targets = {
        "regular_farmer": switch.get("target_regular_farmer"),
        "regular_client": switch.get("target_regular_client"),
        "state_farmer":   switch.get("target_state_farmer"),
        "state_client":   switch.get("target_state_client"),
    }

    # ── Home markers (landed-app detection) ─────────────────────────
    markers = xpaths.get("home_markers", {})
    request.cls.home_markers = {
        "regular_farmer": markers.get("regular_farmer"),
        "regular_client": markers.get("regular_client"),
        "state_farmer":   markers.get("state_farmer"),
        "state_client":   markers.get("state_client"),
    }


# ════════════════════════════════════════════════════════════════════
#  LOGIN FLOW STEPS  (shared by all roles)
# ════════════════════════════════════════════════════════════════════
def language_next(driver, obj, test_flow_steps):
    with allure.step("Next button on language selection screen"):
        if not smart_click(driver, "Next Button (Language)", obj.language_next_xpath, "Next"):
            pytest.fail("Could not find or click the 'Next' button on language selection.")
        test_flow_steps.append({"step": "Click Next on language selection", "status": "Success"})


def picture_permissions(driver, obj, test_flow_steps):
    with allure.step("Allow picture permission"):
        if not smart_click(driver, "Allow picture", obj.allow_picture_button_xpath, "While using the app"):
            pytest.fail("Could not find or click the 'Allow picture' permission button.")
        test_flow_steps.append({"step": "Allow picture permission", "status": "Success"})


def login_permissions_location(driver, obj, test_flow_steps):
    with allure.step("Allow location permission"):
        if not smart_click(driver, "Allow location", obj.allow_location_button_xpath, "While using"):
            pytest.fail("Could not find or click the 'Allow location' permission button.")
        test_flow_steps.append({"step": "Allow location permission", "status": "Success"})


def login_permissions_audio(driver, obj, test_flow_steps):
    with allure.step("Allow audio permission"):
        if not smart_click(driver, "Allow audio", obj.allow_audio_button_xpath, "While using the app"):
            pytest.fail("Could not find or click the 'Allow audio' permission button.")
        test_flow_steps.append({"step": "Allow audio permission", "status": "Success"})


def login_permissions_notifications(driver, obj, test_flow_steps):
    with allure.step("Allow notifications permission"):
        if not smart_click(driver, "Allow notifications", obj.allow_notifications_button_xpath, "Allow"):
            pytest.fail("Could not find or click the 'Allow notifications' permission button.")
        test_flow_steps.append({"step": "Allow notifications permission", "status": "Success"})


def login_enter_phone(driver, obj, test_flow_steps, phone_number):
    with allure.step(f"Enter phone number {phone_number}"):
        if not set_input_value(
            driver,
            obj.phone_number_input_xpath,
            str(phone_number),
            element_name="Mobile Number",
        ):
            pytest.fail("Could not find or interact with the Mobile Number field.")
        test_flow_steps.append({"step": "Enter phone number", "status": "Success", "value": str(phone_number)})
    return login_wait_visible(driver, obj.phone_number_input_xpath)


def login_submit_phone(driver, obj, test_flow_steps):
    with allure.step("Tap Next after phone number"):
        if not smart_click(driver, "Next (login)", obj.next_button_login_xpath, "Next"):
            pytest.fail("Could not find or click the 'Next' button after entering phone number.")
        test_flow_steps.append({"step": "Click Next after phone number", "status": "Success"})


def signup_button(driver, obj, test_flow_steps):
    with allure.step("Tap Sign Up"):
        if not smart_click(driver, "Sign Up", obj.signup_button_login_xpath, "Sign Up"):
            pytest.fail("Could not find or click 'Sign Up'.")
        test_flow_steps.append({"step": "Tap Sign Up", "status": "Success"})

def signup_button_modal(driver, obj, test_flow_steps):
    with allure.step("Tap Sign Up"):
        if not smart_click(driver, "Sign Up", obj.signup_button_modal_xpath, "Sign Up"):
            pytest.fail("Could not find or click 'Sign Up'.")
        test_flow_steps.append({"step": "Tap Sign Up", "status": "Success"})


def login_enter_otp_digits(driver, obj, test_flow_steps, otp):
    with allure.step(f"Enter OTP digits {otp}"):
        if not isinstance(obj.otp_input_xpaths, (list, tuple)):
            pytest.fail("OTP input locators are not configured.")
        for digit, xpath in zip(str(otp), obj.otp_input_xpaths):
            if not set_input_value(driver, xpath, digit, element_name="OTP digit"):
                pytest.fail("Could not enter a digit in the OTP field.")
        test_flow_steps.append({"step": "Enter OTP digits", "status": "Success", "value": str(otp)})


def login_submit_otp(driver, obj, test_flow_steps):
    with allure.step("Tap Verify OTP"):
        if not smart_click(driver, "Verify OTP", obj.verify_otp_button_xpath, "Verify OTP"):
            pytest.fail("Could not find or click 'Verify OTP'.")
        test_flow_steps.append({"step": "Tap Verify OTP", "status": "Success"})


def login_enter_mpin_digits_partial(driver, obj, test_flow_steps, mpin):
    with allure.step(f"Enter mPIN digits {mpin}"):
        xpaths = [
            obj.mpin_input_0_xpath,
            obj.mpin_input_1_xpath,
            obj.mpin_input_2_xpath,
            obj.mpin_input_3_xpath,
        ]
        for digit, xpath in zip(str(mpin), xpaths):
            if not set_input_value(driver, xpath, digit, element_name="mPIN digit"):
                pytest.fail("Could not enter a digit in the mPIN field.")
        test_flow_steps.append({"step": "Enter mPIN digits", "status": "Success"})


def login_enter_mpin_digits(driver, obj, test_flow_steps, mpin="1234"):
    """Enter MPIN into the 4 individual digit boxes (otp_input_0..3)."""
    with allure.step(f"Enter MPIN digits"):
        mpin_xpaths = [
            obj.mpin_input_0_xpath,
            obj.mpin_input_1_xpath,
            obj.mpin_input_2_xpath,
            obj.mpin_input_3_xpath,
        ]
        digits = list(str(mpin))
        if len(digits) != len(mpin_xpaths):
            pytest.fail(f"MPIN '{mpin}' does not have {len(mpin_xpaths)} digits.")
        for digit, xpath in zip(digits, mpin_xpaths):
            if not set_input_value(driver, xpath, digit, element_name="mPIN digit"):
                pytest.fail("Could not enter a digit in the mPIN field.")
        test_flow_steps.append({"step": "Enter MPIN digits", "status": "Success"})


def login_submit_mpin(driver, obj, test_flow_steps):
    with allure.step("Submit / Verify MPIN"):
        if not smart_click(driver, "Verify MPIN", obj.verify_button_login_xpath, "Verify"):
            pytest.fail("Could not find or click the 'Verify mPIN' button.")
        test_flow_steps.append({"step": "Submit MPIN", "status": "Success"})


def login_click_reset_mpin(driver, obj, test_flow_steps):
    with allure.step("Tap Reset mPIN"):
        if not smart_click(driver, "Reset mPIN", obj.reset_mpin_button_xpath, "Reset mPIN"):
            pytest.fail("Could not find or click 'Reset mPIN'.")
        test_flow_steps.append({"step": "Tap Reset mPIN", "status": "Success"})


def login_click_skip_and_continue(driver, obj, test_flow_steps):
    with allure.step("Tap Skip & Continue"):
        if not smart_click(driver, "Skip & Continue", obj.skip_and_continue_xpath, "Skip & Continue"):
            pytest.fail("Could not find or click 'Skip & Continue'.")
        test_flow_steps.append({"step": "Tap Skip & Continue", "status": "Success"})


def login_click_change_mpin(driver, obj, test_flow_steps):
    with allure.step("Tap Change mPIN"):
        if not smart_click(driver, "Change mPIN", obj.change_mpin_button_xpath, "Change mPIN"):
            pytest.fail("Could not find or click 'Change mPIN'.")
        test_flow_steps.append({"step": "Tap Change mPIN", "status": "Success"})


def login_enter_set_mpin(driver, obj, test_flow_steps, mpin):
    with allure.step(f"Enter Set New mPIN {mpin}"):
        if not set_input_value(driver, obj.set_new_mpin_input_xpath, mpin, element_name="Set New mPIN"):
            pytest.fail("Could not enter Set New mPIN.")
        test_flow_steps.append({"step": "Enter Set New mPIN", "status": "Success"})


def login_enter_confirm_mpin(driver, obj, test_flow_steps, mpin):
    with allure.step(f"Enter Confirm New mPIN {mpin}"):
        if not set_input_value(driver, obj.confirm_new_mpin_input_xpath, mpin, element_name="Confirm New mPIN"):
            pytest.fail("Could not enter Confirm New mPIN.")
        test_flow_steps.append({"step": "Enter Confirm New mPIN", "status": "Success"})


def login_submit_set_mpin(driver, obj, test_flow_steps):
    with allure.step("Tap Set mPIN & Continue"):
        if not smart_click(driver, "Set mPIN & Continue", obj.set_mpin_continue_xpath, "Set mPIN & Continue"):
            pytest.fail("Could not find or click 'Set mPIN & Continue'.")
        test_flow_steps.append({"step": "Tap Set mPIN & Continue", "status": "Success"})


def login_enter_registration_name(driver, obj, test_flow_steps, name):
    with allure.step(f"Enter Farmer Name {name}"):
        if not set_input_value(driver, obj.farmer_name_input_xpath, name, element_name="Farmer Name"):
            pytest.fail("Could not enter Farmer Name.")
        test_flow_steps.append({"step": "Enter Farmer Name", "status": "Success", "value": name})


# def login_enter_registration_mobile(driver, obj, test_flow_steps, mobile):
#     with allure.step(f"Enter registration mobile {mobile}"):
#         if not set_input_value(driver, obj.registration_mobile_xpath, mobile, element_name="Registration Mobile"):
#             pytest.fail("Could not enter registration mobile.")
#         test_flow_steps.append({"step": "Enter registration mobile", "status": "Success", "value": mobile})

def login_enter_registration_mobile(driver, obj, test_flow_steps, phone_number):
    with allure.step(f"Enter phone number {phone_number}"):
        if not set_input_value(
            driver,
            obj.registration_mobile_xpath,
            str(phone_number),
            element_name="Mobile Number",
        ):
            pytest.fail("Could not find or interact with the Mobile Number field.")
        test_flow_steps.append({"step": "Enter phone number", "status": "Success", "value": str(phone_number)})
    return login_wait_visible(driver, obj.phone_number_input_xpath)

def login_submit_registration(driver, obj, test_flow_steps):
    with allure.step("Submit registration"):
        if not smart_click(driver, "Register", obj.register_button_xpath, "Register"):
            pytest.fail("Could not find or click the registration action.")
        test_flow_steps.append({"step": "Submit registration", "status": "Success"})

def android_back(driver, obj, test_flow_steps):
    with allure.step("Android back"):
        time.sleep(10)
        if not android_back_func(driver):
            pytest.fail("Failed Android back")
        test_flow_steps.append({"step": "Android back", "status": "Success"})

def logout_button(driver, obj, test_flow_steps):
    with allure.step("Tap Logout"):
        if not smart_click(driver, "Logout", obj.logout_button_xpath, "Logout"):
            pytest.fail("Could not find or click 'Logout'.")
        test_flow_steps.append({"step": "Tap Logout", "status": "Success"})

def use_another_number_button(driver, obj, test_flow_steps):
    with allure.step("Tap Use Another Number"):
        if not smart_click(driver, "Use Another Number", obj.use_another_number_button_xpath, "Use Another Number"):
            pytest.fail("Could not find or click 'Use Another Number'.")
        test_flow_steps.append({"step": "Tap Use Another Number", "status": "Success"})

def hamburger_menu(driver, obj, test_flow_steps):
    with allure.step("16. Click Hamburger menu"):
        if not smart_click(driver, "Hamburger menu", obj.hamburger_menu_icon_xpath):
            print("hamburger_menu_icon_xpath =", obj.hamburger_menu_icon_xpath)
            pytest.fail("Could not find or click the 'Hamburger' menu.")
        test_flow_steps.append({"step": "Click Hamburger menu", "status": "Success"})

def hamburger_menu_2(driver, obj, test_flow_steps):
    with allure.step("16. Click Hamburger menu"):
        if not smart_click(driver, "Hamburger menu", obj.hamburger_menu_icon_2_xpath):
            print("hamburger_menu_icon_2_xpath =", obj.hamburger_menu_icon_2_xpath)
            pytest.fail("Could not find or click the 'Hamburger' menu.")
        test_flow_steps.append({"step": "Click Hamburger menu", "status": "Success"})

def switch_toggle_icon(driver, obj, test_flow_steps):
    with allure.step("16. Click Switch Toggle"):
        if not smart_click(driver, "Switch Toggle", obj.switch_toggle_button_xpath):
            print("switch_toggle_button_xpath =", obj.switch_toggle_button_xpath)
            pytest.fail("Could not find or click the 'Switch Toggle' button.")
        test_flow_steps.append({"step": "Click Switch Toggle", "status": "Success"})

def do_login(driver, obj, test_flow_steps, phone_number, mpin="1234", handle_permissions=True):
    """
    Full shared login flow: (optional permissions) → language → phone → MPIN.
    Lands on whichever role's home the number resolves to by priority.
    Individual permission steps are best-effort so tests still run when the OS
    dialogs don't appear (e.g. permissions already granted on a warm install).
    """
    if handle_permissions:
        for step in (
            login_permissions_notifications,
            picture_permissions,
            login_permissions_location,
            login_permissions_audio,
        ):
            try:
                step(driver, obj, test_flow_steps)
            except Exception as e:
                print(f"[login] Permission step {step.__name__} skipped: {e}")

    try:
        language_next(driver, obj, test_flow_steps)
    except Exception as e:
        print(f"[login] Language screen skipped: {e}")

    login_enter_phone(driver, obj, test_flow_steps, phone_number)
    login_submit_phone(driver, obj, test_flow_steps)
    # login_enter_mpin_digits(driver, obj, test_flow_steps, mpin)
    login_submit_mpin(driver, obj, test_flow_steps)
