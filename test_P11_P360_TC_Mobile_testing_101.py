import sys
import os
import importlib.util
if hasattr(sys, '_MEIPASS'):
    sys.path.append(sys._MEIPASS)

from appium.webdriver.common.appiumby import AppiumBy
from pathlib import Path
ROOT_DIR = str(Path(__file__).parent.parent.parent.parent.parent.parent)
os.chdir(ROOT_DIR)
print("\n Root in TSscript: ", ROOT_DIR)
sys.path.append(os.path.join(ROOT_DIR,""))
sys.path.append(os.path.join(ROOT_DIR,"core_engine"))
sys.path.append(os.path.join(ROOT_DIR,"gendir"))
from appium.webdriver.appium_service import AppiumService
# from core_engine.mobile.android.src.python.util.readData import Read_data
# from core_engine.mobile.android.src.python.util.objectData import Read_obj_data
# from core_engine.mobile.keywords.mobile_global_keywords import MobileGlobKeywords
from mobile_global_keywords import MobileGlobKeywords
# from core_engine.mobile.android.src.python.util.run_config import ExecutionConfiguration
file_path =  __file__
file_list = file_path.split("/") # get userId

import pandas as pd

df = pd.DataFrame({
    'index': [0, 1, 2, 3, 4],
    'input_username': ['user1', 'user2', '', 'user4', 'user5'],
    'input_password': ['pass1', 'wrongpass', 'pass3', '', 'pass5'],
    'expected_status': ['success', 'failure', 'failure', 'failure', 'success'],
    'comment': ['Valid credentials', 'Invalid password', 'Missing username', 'Missing password', 'Valid case']
})

APPIUM_PORT = 4723
APPIUM_HOST = '103.152.114.177'



class Test_P11_P360_TC_Mobile_testing_101:
  def test_P11_P360_TC_Mobile_testing_101(self):

    testCaseId = '5e20d7af-77a8-4c16-9786-93a7d2f494b3'
    # userId = file_list[-3]
    glob = MobileGlobKeywords()
    # data = Read_data()
    # rf = ExecutionConfiguration()
    # obj = Read_obj_data()
    Obj = {
    "mobile_testing-click_playstore": {
        "id": "input-username",
        "accessbiblity_id": "acc-username",
        "xpath": '//android.widget.RelativeLayout[@content-desc="Play Store"]'
    },
    "LoginPage-passwordField": {
        "id": "input-password",
        "accessbiblity_id": "acc-password",
        "xpath": "//input[@id='password']"
    },
    "LoginPage-loginButton": {
        "id": "btn-login",
        "accessbiblity_id": "acc-login",
        "xpath": "//button[@type='submit']"
    },
    "DashboardPage-userIcon": {
        "id": "icon-user",
        "accessbiblity_id": "acc-usericon",
        "xpath": "//img[@class='user-icon']"
    }
}
    # Obj = obj.read_obj_data(testCaseId)
    # runConfig, testDataId = rf.run_config(userId, testCaseId)
    runConfig,testDataId=(
    {
        "platformName": "Android",
        "deviceAdbCode": "b0224be",
        
        "platformVersion": "11.0",
        
        
        
    },
    "d9a3f5b4-763a-44ad-908f-4e9e4d3ea321"
)
    print('TestData For TestSuite: ',testDataId)
    # Data = data.read_data(testDataId,testCaseId)
    Data=df
    # allow_ss = runConfig['screenshot']
    allow_ss=True
    print('INSIDE TEST SCRIPT FUNCTION ------> execution config: ',runConfig)


     ################ test script steps begins here   ################

    glob.invokeDevice(runConfig)
    glob.click(stepNo= '1',testStep= 'clicking',objectName=Obj['mobile_testing-click_playstore'],objectN='click_playstore', expected = '',allow_screenshot = allow_ss)
    # glob.click(stepNo= '2',testStep= 'clicking',objectName=Obj['mobile_testing-Click_search_icon_inside_paystore'],objectN='Click_search_icon_inside_paystore', expected = '',allow_screenshot = allow_ss)
    # glob.click(stepNo= '3',testStep= 'clicking searchbar for typing',objectName=Obj['mobile_testing-paystore_searchbar_before_type_click'],objectN='paystore_searchbar_before_type_click', expected = '',allow_screenshot = allow_ss)
    # glob.type(stepNo= '4',testStep= 'typing appname in searchabar',objectName=Obj['mobile_testing-type_whatsapp'], dataField=Data['Text_typing'][0],objectN='type_whatsapp',dataFieldName='Text_typing', expected = '',allow_screenshot = allow_ss)
    glob.driverClose(stepNo= '4', testStep = 'Successfully closing execution driver -> ', expected = 'Test Execution Completed - Session Closed', allow_screenshot = allow_ss)
    ts_path = 'test_P11_P360_TC_Mobile_testing_101.py'
    try:
          del sys.modules[ts_path]
    except:
          pass
    

if __name__ == "__main__":
    test_instance = Test_P11_P360_TC_Mobile_testing_101()
    test_instance.test_P11_P360_TC_Mobile_testing_101()
