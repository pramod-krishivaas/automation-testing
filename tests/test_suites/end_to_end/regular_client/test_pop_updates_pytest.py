import time
import allure
import pytest
import json
import os

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy

from utils.location_utils import reset_device_location
from tests.pages.regular_client.regular_client_pop_updates_page import (
   farm_card, camera_icon, image_capture_icon, video_capture_icon, stop_video_capture_icon, load_locators_once, calendar_toggle,
   audio_capture_icon, audio_stop_icon, image_comment_input, image_save_btn, general_comment_input, general_remark_audio_capture_icon, general_remark_audio_stop_icon,
   submit_btn, farmer, farmer_list_tab, three_dots_icon, profile_btn, pop_update_tab, plus_icon, pop_event_date, pop_update_button
)
from tests.pages.regular_client.regular_client_onboarding_page import (
    set_run_location
)

@allure.epic("POP Updates Flow")
@allure.feature("POP Updates")
class TestPOPUpdates:

    @pytest.fixture(scope="class", autouse=True)
    def setup(self, request):
        load_locators_once(self, request)

    @allure.story("Successful POP Updates Flow")
    @allure.title("E2E_RF_005 -- Provide media and verify in POP Updates")
    def test_E2E_RF_005(self, driver):
            test_flow_steps = []
            try:
                farmer_list_tab(driver, self, test_flow_steps)
                farmer(driver, self, test_flow_steps)
                farm_card(driver, self, test_flow_steps)
                set_run_location(driver, self, test_flow_steps)
                three_dots_icon(driver, self, test_flow_steps)
                time.sleep(3)
                profile_btn(driver, self, test_flow_steps)
                pop_update_tab(driver, self, test_flow_steps)
                plus_icon(driver, self, test_flow_steps)
                calendar_toggle(driver, self, test_flow_steps)
                pop_event_date(driver, self, test_flow_steps)
                pop_update_button(driver, self, test_flow_steps)
                camera_icon(driver, self, test_flow_steps)
                image_capture_icon(driver, self, test_flow_steps)
                image_comment_input(driver, self, test_flow_steps)
                image_save_btn(driver, self, test_flow_steps)
                time.sleep(3) # Wait for image to be saved
                camera_icon(driver, self, test_flow_steps)
                video_capture_icon(driver, self, test_flow_steps)
                time.sleep(3)
                stop_video_capture_icon(driver, self, test_flow_steps)

                time.sleep(3)
                audio_capture_icon(driver, self, test_flow_steps)
                time.sleep(3) # Wait for audio recording to complete
                audio_stop_icon(driver, self, test_flow_steps)
                # time.sleep(2)
                general_comment_input(driver, self, test_flow_steps)
                general_remark_audio_capture_icon(driver, self, test_flow_steps)
                time.sleep(3) # Wait for audio recording to complete
                general_remark_audio_stop_icon(driver, self, test_flow_steps)
                submit_btn(driver, self, test_flow_steps)

            finally:
                reset_device_location(driver)
                os.makedirs("test-flows", exist_ok=True)
                with open("test-flows/regular_client_pop_updates_flow_success.json", "w") as f:
                    json.dump(test_flow_steps, f, indent=4)


