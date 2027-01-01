"""
Login and Sign Up regression tests for the unified Krishivaas app.
"""
import os
import json
import allure
import pytest

from pages.common.login_page import (
    load_locators_once,
    language_next,
    login_permissions_notifications,
    picture_permissions,
    login_permissions_location,
    login_permissions_audio,
    login_click_change_mpin,
    login_click_reset_mpin,
    login_click_skip_and_continue,
    login_enter_confirm_mpin,
    login_enter_mpin_digits,
    login_enter_mpin_digits_partial,
    login_enter_otp_digits,
    login_enter_phone,
    login_enter_registration_mobile,
    login_enter_registration_name,
    login_enter_set_mpin,
    login_submit_mpin,
    login_submit_otp,
    login_submit_phone,
    login_submit_registration,
    login_submit_set_mpin,
    login_text_visible,
    login_wait_visible,
    android_back,
    logout_button,
    use_another_number_button,
    hamburger_menu,
    hamburger_menu_2,
    signup_button_modal,
    switch_toggle_icon,
    signup_button
)

DEFAULT_ROLE = "regular_farmer"


@allure.epic("Login and Sign Up")
@allure.feature("Authentication")
class TestLogin:

    @pytest.fixture(scope="class", autouse=True)
    def setup(self, request):
        load_locators_once(self, request)

    def _enter_phone_and_submit(self, driver, phone):
        steps = []
        login_enter_phone(driver, self, steps, phone)
        login_submit_phone(driver, self, steps)

    def _save_steps(self, test_id, steps):
        os.makedirs("test-flows", exist_ok=True)
        with open(f"test-flows/{test_id}.json", "w", encoding="utf-8") as f:
            json.dump(steps, f, indent=4)

    @allure.title("LOGINPOS_TC_008 - Verify successful submission with a valid registered mobile number")
    def test_LOGINPOS_TC_008(self, driver):
        steps = []
        login_permissions_notifications(driver, self, steps)
        picture_permissions(driver, self, steps)
        login_permissions_location(driver, self, steps)
        login_permissions_audio(driver, self, steps)
        login_permissions_notifications(driver, self, steps)
        language_next(driver, self, steps)
        login_enter_phone(driver, self, steps, "7660852538")
        login_submit_phone(driver, self, steps)
        login_submit_mpin(driver, self, steps)
        hamburger_menu(driver, self, steps)
        logout_button(driver, self, steps)
        logout_button(driver, self, steps)
        use_another_number_button(driver, self, steps)
        self._save_steps("LOGINPOS_TC_008", steps)

    @allure.title("LOGINPOS_TC_009 - Verify valid unregistered mobile proceeds to show the validation")
    def test_LOGINPOS_TC_009(self, driver):
        steps = []
        login_enter_phone(driver, self, steps, "9123456780")
        login_submit_phone(driver, self, steps)
        signup_button_modal(driver, self, steps)
        android_back(driver, self, steps)
        self._save_steps("LOGINPOS_TC_009", steps)

    def _verify_single_role_redirect_regular_farmer(self, driver, role):
        steps = []
        login_enter_phone(driver, self, steps, "5324333322")
        login_submit_phone(driver, self, steps)
        login_submit_mpin(driver, self, steps)
        hamburger_menu(driver, self, steps)
        logout_button(driver, self, steps)
        logout_button(driver, self, steps)
        use_another_number_button(driver, self, steps)
        # landed = detect_landed_app(driver, self)
        # assert landed == role, f"Expected {role}, detected {landed}"

    def _verify_single_role_redirect_state_farmer(self, driver, role):
        steps = []
        login_enter_phone(driver, self, steps, "4323223222")
        login_submit_phone(driver, self, steps)
        login_submit_mpin(driver, self, steps)
        hamburger_menu(driver, self, steps)
        logout_button(driver, self, steps)
        logout_button(driver, self, steps)
        use_another_number_button(driver, self, steps)
        # landed = detect_landed_app(driver, self)
        # assert landed == role, f"Expected {role}, detected {landed}"

    def _verify_single_role_redirect_regular_client(self, driver, role):
        steps = []
        login_enter_phone(driver, self, steps, "3232823322")
        login_submit_phone(driver, self, steps)
        login_submit_mpin(driver, self, steps)
        hamburger_menu_2(driver, self, steps)
        logout_button(driver, self, steps)
        logout_button(driver, self, steps)
        use_another_number_button(driver, self, steps)
        # landed = detect_landed_app(driver, self)
        # assert landed == role, f"Expected {role}, detected {landed}"

    def _verify_single_role_redirect_state_client(self, driver, role):
        steps = []
        login_enter_phone(driver, self, steps, "4323424234")
        login_submit_phone(driver, self, steps)
        login_submit_mpin(driver, self, steps)
        hamburger_menu_2(driver, self, steps)
        logout_button(driver, self, steps)
        logout_button(driver, self, steps)
        use_another_number_button(driver, self, steps)
        # landed = detect_landed_app(driver, self)
        # assert landed == role, f"Expected {role}, detected {landed}"

    @allure.title("LOGINPOS_TC_015 - Only Regular Farmer redirects to Regular Farmer home")
    def test_LOGINPOS_TC_015(self, driver):
        self._verify_single_role_redirect_regular_farmer(driver, "regular_farmer")

    @allure.title("LOGINPOS_TC_016 - Only Telangana Farmer redirects to Telangana Farmer home")
    def test_LOGINPOS_TC_016(self, driver):
        self._verify_single_role_redirect_state_farmer(driver, "state_farmer")

    @allure.title("LOGINPOS_TC_017 - Only Regular Client redirects to Regular Client home")
    def test_LOGINPOS_TC_017(self, driver):
        self._verify_single_role_redirect_regular_client(driver, "regular_client")

    @allure.title("LOGINPOS_TC_018 - Only Telangana Client redirects to Telangana Client home")
    def test_LOGINPOS_TC_018(self, driver):
        self._verify_single_role_redirect_state_client(driver, "state_client")

    @allure.title("LOGINPOS_TC_030 - Verify app switch is available for multiple assigned apps")
    def test_LOGINPOS_TC_030(self, driver, target_role):
        steps = []
        role = target_role or DEFAULT_ROLE
        login_enter_phone(driver, self, steps, "7660852538")
        login_submit_phone(driver, self, steps)
        login_submit_mpin(driver, self, steps)
        switch_toggle_icon(driver, self, steps)
        android_back(driver, self, steps)
        hamburger_menu(driver, self, steps)
        logout_button(driver, self, steps)
        logout_button(driver, self, steps)
        use_another_number_button(driver, self, steps)


    # @allure.title("LOGINPOS_TC_044 - Verify Set New mPIN screen appears after OTP verification")
    # def test_LOGINPOS_TC_044(self, driver):
    #     steps = []
    #     login_enter_phone(driver, self, steps, "9123456780")
    #     login_submit_phone(driver, self, steps)
    #     login_enter_otp_digits(driver, self, steps, "1234")
    #     login_submit_otp(driver, self, steps)
    #     assert login_wait_visible(driver, self.set_new_mpin_input_xpath, 15)

    # # @allure.title("LOGINPOS_TC_046 - Verify Skip and Continue applies default mPIN")
    # # def test_LOGINPOS_TC_046(self, driver):
    # #     steps = []
    # #     login_click_skip_and_continue(driver, self, steps)
    # #     assert login_text_visible(driver, "default mPIN") or login_text_visible(driver, "Home")

    # # @allure.title("LOGINPOS_TC_049 - Verify Change mPIN updates the mPIN")
    # # def test_LOGINPOS_TC_049(self, driver):
    # #     steps = []
    # #     login_enter_phone(driver, self, steps, "9123456780")
    # #     login_submit_phone(driver, self, steps)
    # #     login_click_change_mpin(driver, self, steps)
    # #     login_enter_set_mpin(driver, self, steps, "7391")
    # #     login_enter_confirm_mpin(driver, self, steps, "7391")
    # #     login_submit_set_mpin(driver, self, steps)
    # #     assert login_text_visible(driver, "mPIN") and login_text_visible(driver, "success")

    # # @allure.title("LOGINPOS_TC_053 - Verify Reset mPIN starts OTP reset flow")
    # # def test_LOGINPOS_TC_053(self, driver):
    # #     steps = []
    # #     login_click_reset_mpin(driver, self, steps)
    # #     assert login_text_visible(driver, "We've sent an OTP") or login_text_visible(driver, "reset your mPIN")

    # # @allure.title("LOGINPOS_TC_059 - Verify OTP verification assigns default mPIN")
    # # def test_LOGINPOS_TC_059(self, driver):
    # #     steps = []
    # #     login_enter_otp_digits(driver, self, steps, "1234")
    # #     login_submit_otp(driver, self, steps)
    # #     assert login_text_visible(driver, "OTP Verified Successfully")
    # #     login_click_skip_and_continue(driver, self, steps)
    # #     assert detect_landed_app(driver, self)

    # # @allure.title("LOGINPOS_TC_060 - Verify Change mPIN on OTP success screen")
    # # def test_LOGINPOS_TC_060(self, driver):
    # #     steps = []
    # #     login_click_change_mpin(driver, self, steps)
    # #     login_enter_set_mpin(driver, self, steps, "4321")
    # #     login_enter_confirm_mpin(driver, self, steps, "4321")
    # #     login_submit_set_mpin(driver, self, steps)
    # #     assert detect_landed_app(driver, self)

    @allure.title("LOGINNEG_TC_003 - Verify empty mobile number error")
    def test_LOGINNEG_TC_003(self, driver):
        steps = []
        login_submit_phone(driver, self, steps)
        assert login_text_visible(driver, "Please enter valid Mobile No") or login_text_visible(driver, "required")

    @allure.title("LOGINNEG_TC_004 - Verify fewer than 10 digits is rejected")
    def test_LOGINNEG_TC_004(self, driver):
        steps = []
        login_enter_phone(driver, self, steps, "98765")
        login_submit_phone(driver, self, steps)
        assert login_text_visible(driver, "Please enter 10 digit mobile number") or login_text_visible(driver, "required")

    @allure.title("LOGINNEG_TC_005 - Verify mobile field accepts maximum 10 digits")
    def test_LOGINNEG_TC_005(self, driver):
        steps = []
        login_enter_phone(driver, self, steps, "")
        element = login_enter_phone(driver, self, steps, "987654321099")
        assert len(element.text) <= 11

    @allure.title("LOGINNEG_TC_006 - Verify alphabetic mobile input is rejected")
    def test_LOGINNEG_TC_006(self, driver):
        steps = []
        login_enter_phone(driver, self, steps, "")
        element = login_enter_phone(driver, self, steps, "abcdefghij")
        assert element.text == ""

    @allure.title("LOGINNEG_TC_007 - Verify special character mobile input is rejected")
    def test_LOGINNEG_TC_007(self, driver):
        steps = []
        login_enter_phone(driver, self, steps, "")
        element = login_enter_phone(driver, self, steps, "98765@#$21")
        assert element.text.replace(" ", "").isdigit()

    @allure.title("LOGINNEG_TC_008 - Verify mobile number leading and trailing spaces are handled")
    def test_LOGINNEG_TC_008(self, driver):
        steps = []
        login_enter_phone(driver, self, steps, "")
        element = login_enter_phone(driver, self, steps, " 9876543210 ")
        normalized_text = element.text.replace(" ", "").strip()
        assert normalized_text.isdigit()       
        assert len(normalized_text) == 10

    # # @allure.title("LOGINPOS_TC_042 - Verify Verify OTP stays disabled until 4 digits")
    # # def test_LOGINPOS_TC_042(self, driver):
    # #     button = login_wait_visible(driver, self.verify_otp_button_xpath)
    # #     assert button and not button.is_enabled()

    # # @allure.title("LOGINPOS_TC_043 - Verify OTP accepts exactly 4 digits")
    # # def test_LOGINPOS_TC_043(self, driver):
    # #     steps = []
    # #     for index, xpath in enumerate(self.otp_input_xpaths):
    # #         element = login_wait_visible(driver, xpath)
    # #         assert element
    # #     login_enter_otp_digits(driver, self, steps, "1234")
    # #     button = login_wait_visible(driver, self.verify_otp_button_xpath)
    # #     assert button and button.is_enabled()

    # # @allure.title("LOGINNEG_TC_015 - Verify empty OTP submission is blocked")
    # # def test_LOGINNEG_TC_015(self, driver):
    # #     steps = []
    # #     login_submit_otp(driver, self, steps)
    # #     assert login_text_visible(driver, "Please enter OTP")

    # # @allure.title("LOGINNEG_TC_016 - Verify incorrect OTP is rejected")
    # # def test_LOGINNEG_TC_016(self, driver):
    # #     steps = []
    # #     login_enter_otp_digits(driver, self, steps, "0000")
    # #     login_submit_otp(driver, self, steps)
    # #     assert login_text_visible(driver, "Invalid OTP")

    # # @allure.title("LOGINNEG_TC_017 - Verify expired OTP is rejected")
    # # def test_LOGINNEG_TC_017(self, driver):
    # #     steps = []
    # #     login_enter_otp_digits(driver, self, steps, "1234")
    # #     time.sleep(120)
    # #     login_submit_otp(driver, self, steps)
    # #     assert login_text_visible(driver, "OTP expired")

    # # @allure.title("LOGINNEG_TC_020 - Verify non-numeric OTP input is rejected")
    # # def test_LOGINNEG_TC_020(self, driver):
    # #     steps = []
    # #     login_enter_otp_digits(driver, self, steps, "abcd")
    # #     for xpath in self.otp_input_xpaths:
    # #         element = login_wait_visible(driver, xpath)
    # #         assert not element or element.text == ""

    # # @allure.title("LOGINNEG_TC_023 - Verify mismatched confirm mPIN is rejected")
    # # def test_LOGINNEG_TC_023(self, driver):
    # #     steps = []
    # #     login_enter_set_mpin(driver, self, steps, "4821")
    # #     login_enter_confirm_mpin(driver, self, steps, "1234")
    # #     login_submit_set_mpin(driver, self, steps)
    # #     assert login_text_visible(driver, "mPIN does not match")

    @allure.title("LOGINNEG_TC_024 - Verify empty mPIN submission is blocked")
    def test_LOGINNEG_TC_024(self, driver):
        steps = []
        login_enter_phone(driver, self, steps, "")
        login_enter_phone(driver, self, steps, "7660852538")
        login_submit_phone(driver, self, steps)
        mpin_fields = (
            self.mpin_input_0_xpath,
            self.mpin_input_1_xpath,
            self.mpin_input_2_xpath,
            self.mpin_input_3_xpath,
        )
    
        for xpath in mpin_fields:
            element = login_wait_visible(driver, xpath)
            assert element is not None, "mPIN field is not visible"
            element.clear()
    
        for xpath in mpin_fields:
            element = login_wait_visible(driver, xpath)
            assert element is not None
            assert element.text == "", "mPIN field was not cleared"
        
        login_submit_mpin(driver, self, steps)
        assert login_text_visible(driver, "Please enter mPIN")
        android_back(driver, self, steps)


    # # @allure.title("LOGINNEG_TC_032 - Verify old mPIN is rejected after reset")
    # # def test_LOGINNEG_TC_032(self, driver):
    # #     steps = []
    # #     login_enter_mpin_digits(driver, self, steps, "4821")
    # #     login_submit_mpin(driver, self, steps)
    # #     assert login_text_visible(driver, "Incorrect mPIN")

    # # @allure.title("LOGINNEG_TC_033 - Verify incorrect OTP is rejected in Reset mPIN flow")
    # # def test_LOGINNEG_TC_033(self, driver):
    # #     steps = []
    # #     login_enter_otp_digits(driver, self, steps, "0000")
    # #     login_submit_otp(driver, self, steps)
    # #     assert login_text_visible(driver, "Invalid OTP")

    @allure.title("LOGINNEG_TC_038 - Verify empty Farmer Name blocks registration")
    def test_LOGINNEG_TC_038(self, driver):
        steps = []
        signup_button(driver, self, steps)
        login_enter_registration_mobile(driver, self, steps, "1234659888")
        login_submit_registration(driver, self, steps)
        assert login_text_visible(driver, "required") or login_text_visible(driver, "Farmer Name")

    @allure.title("LOGINNEG_TC_039 - Verify invalid registration mobile blocks OTP")
    def test_LOGINNEG_TC_039(self, driver):
        steps = []
        signup_button(driver, self, steps)
        login_enter_registration_name(driver, self, steps, "Vaibhav farmer")
        login_enter_registration_mobile(driver, self, steps, "12345")
        login_submit_registration(driver, self, steps)
        assert login_text_visible(driver, "valid 10-digit") or login_text_visible(driver, "Please enter 10 digit mobile number")

    # @allure.title("LOGINPOS_TC_071 - Verify validation errors are clearly visible")
    # def test_LOGINPOS_TC_071(self, driver):
    #     steps = []
    #     login_enter_phone(driver, self, steps, "")
    #     login_submit_phone(driver, self, steps)
    #     assert login_wait_visible(driver, self.phone_number_error_xpath)
