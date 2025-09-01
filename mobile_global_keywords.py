import sys
import os
import uuid
import time
import allure
import logging
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
from appium.options.windows import WindowsOptions
from appium.options.ios import XCUITestOptions
from selenium.webdriver.support.select import Select

# from lib2to3.pgen2 import driver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from allure_commons.types import AttachmentType
from selenium.webdriver.common.action_chains import ActionChains

from datetime import datetime
from pathlib import Path
import varval
ROOT_DIR = str(Path(__file__).parent.parent.parent)
NEW_DIR=os.path.join(ROOT_DIR,"")
sys.path.append(NEW_DIR)
CUR_DIR = str(Path(__file__).parent.parent.parent.parent)
sys.path.append(os.path.join(CUR_DIR,""))
print("\n ROOT_DIR in Mobile Glb Keywords: ",ROOT_DIR)
print("\n NEW_DIR in Mobile Glb Keywords: ",NEW_DIR)
print("\n CUR_DIR in Mobile Glb Keywords: ",CUR_DIR)
# from core_engine.mobile.android.src.python.util import constants
import time
# import adbutils
from selenium.webdriver.common.keys import Keys
# from pyjavaproperties import Properties
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains


# print("In mobile globalKeywords file Value of os.getenv('PYTHON_ENV') is ", os.getenv("PYTHON_ENV"))
# if  os.getenv("PYTHON_ENV") != "LOCAL":
#     print("\n PYTHON_ENV AS SYSTEM BASED")
# else:
#     from dotenv import load_dotenv
#     load_dotenv(".env")
#     print("\n PYTHON_ENV AS LOCAL .env")
   



class MobileGlobKeywords:
    
    def __init__(self):
        
        print("  _____________   Mobile globalKeywords init --- method invoked   _____________  ")
        self.driver = None
        self.logger = logging.getLogger()
        self.logger.setLevel(logging.INFO)
        self.webBrowserName = None
        self.cellData = None
        self.userId = None
        self.orgId = None
        self.accountId = None
        self.projectId = None
        self.dataForTD = None
        self.checkingIfElse = None
          
          
    def invokeDevice(self, configDetail: dict):
        
        with allure.step("Invoke Device Of Type --> "+ str(configDetail['platformName']).upper()): 
            try:  
                print("\n Inside invokeDevice() ------> Inside try block")
                
                currentStartTime = datetime.now()
                stepNo = '0'
                
                if configDetail["platformName"] == "Android":
                     
                    if configDetail["deviceAdbCode"] : # in device_name_list
                            
                            my_options = UiAutomator2Options()

                            my_options.platform_name = configDetail["platformName"]
                            # my_options.is_headless = False
                            my_options.udid = configDetail["deviceAdbCode"]
                            print(configDetail['deviceAdbCode'])
                            # my_options.device_name = configDetail["deviceAdbCode"]
                            # my_options.set_capability("platformVersion", configDetail["platformVersion"])  
                            # my_options.app_package = configDetail["appPackage"] 
                            # my_options.app_activity = configDetail["appActivity"] 
                            my_options.ignore_hidden_api_policy_error = True
                            my_options.auto_grant_permissions = True
                            my_options.no_reset = True
                            my_options.full_reset=False
                            my_options.dont_stop_app_on_reset=True
                            
                            
                            print(f""" Inside invokeDevice() confi detail:-----\n
                                    
                                    configDetail["platformName"] = {configDetail["platformName"]},\n
                                    configDetail["platformVersion"] = {configDetail["platformVersion"]},\n
                                    configDetail["deviceAdbCode"] = {configDetail["deviceAdbCode"]},\n
                                    
                                    auto_grant_permissions = True \n
                                    
                                """)
                            # add below lines under line number 130 
                                # remote_adb_host = {os.environ['ADB_REMOTE_HOST']},\n
                                #     adb_port = {os.environ['ADB_PORT']},\n

                            
                            self.driver = webdriver.Remote(command_executor= "http://127.0.0.1:4727",options=my_options)
                            print("\n Started Driver as self.driver = ",self.driver)
                            
                            print("\n Driver Session ID => ", self.driver)
                            # configDetail.clear()
                            print("\nCONFIG CLEAR:--\t", configDetail)
                            self.takeScreenshot(True)
                            currentEndTime = datetime.now()
                            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= True)
                            self.stepNumber(stepnum= stepNo)
                            print("report sucess message going")
                            self.reportSuccess("Device Invoked successfully",True)
                            print("after report sucess")

                    else:
                                                    
                            print("Target Device Not Found")

                if configDetail["platformName"]=="IOS":
                    if configDetail["deviceAdbCode"]:
                        my_options = XCUITestOptions()

                        my_options.platform_name = configDetail["platformName"]
                        my_options.udid=configDetail["deviceAdbCode"]
                        my_options.no_reset = True
                        my_options.full_reset = False
                        my_options.auto_accept_alerts = True
                        my_options.use_new_wda = False
                        my_options.launch_timeout = 500000
                        my_options.connect_hardware_keyboard = True
                        
                        print(f""" Inside invokeDevice() confi detail:-----\n
                                    
                                    configDetail["platformName"] = {configDetail["platformName"]},\n
                                    configDetail["platformVersion"] = {configDetail["platformVersion"]},\n
                                    configDetail["deviceAdbCode"] = {configDetail["deviceAdbCode"]},\n
                                    configDetail["appPackage"] = {configDetail["appPackage"]},\n
                                    configDetail["appActivity"] = {configDetail["appActivity"]},\n
                                    auto_grant_permissions = True \n
                                    
                            """)
                        
                        self.driver=webdriver.Remote(command_executor= "http://103.152.114.177:4723",options=my_options)
                        print("\n Started Driver as self.driver = ",self.driver)
                            
                        print("\n Driver Session ID => ", self.driver)
                    
                        configDetail.clear()
                        print("\nCONFIG CLEAR:--\t", configDetail)
                        self.takeScreenshot(True)
                        currentEndTime = datetime.now()
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= False)
                        self.stepNumber(stepnum= stepNo)
                        self.reportSuccess("Device Invoked successfully",True)

                    else:
                        print("Target Device Not Found")

                if configDetail["platformName"]=="Windows":
                     if configDetail["deviceAdbCode"]:
                        my_options = WindowsOptions()

                        my_options.platform_name = configDetail["platformName"]
                        my_options.automation_name = "Windows"
                        my_options.device_name = configDetail["deviceAdbCode"]
                        my_options.app = "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App"
                        print(f""" Inside invokeDevice() confi detail:-----\n
                                    
                                    configDetail["platformName"] = {configDetail["platformName"]},\n
                                    configDetail["platformVersion"] = {configDetail["platformVersion"]},\n
                                    configDetail["deviceAdbCode"] = {configDetail["deviceAdbCode"]},\n
                                    configDetail["appPackage"] = {configDetail["appPackage"]},\n
                                    configDetail["appActivity"] = {configDetail["appActivity"]},\n
                                    auto_grant_permissions = True \n
                                    
                            """)
                        self.driver=webdriver.Remote(command_executor= "http://127.0.0.1:4723",options=my_options)
                        print("\n Started Driver as self.driver = ",self.driver)
                            
                        print("\n Driver Session ID => ", self.driver)
                    
                        configDetail.clear()
                        print("\nCONFIG CLEAR:--\t", configDetail)
                        self.takeScreenshot(True)
                        currentEndTime = datetime.now()
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= False)
                        self.stepNumber(stepnum= stepNo)
                        self.reportSuccess("Device Invoked successfully",True)
                     else: 
                          print("target device not found")
                
            except Exception as err:
                
                print("Error While Invoking invokeDevice()... Error:",err)
                self.takeScreenshot(False)
                currentEndTime = datetime.now()
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= False)
                self.stepNumber(stepnum= stepNo)
                message = "Failed to establish Connection." 
                self.reportFailure(message, False)
            
    
        ## add rts name calling step
    
    
    def rts_name(self, stepNo: str, testStep: str, rtsName: str, allow_screenshot: bool):
        
        ''' Calling Reusable Test Step '''
        
        with allure.step(testStep):
                currentStartTime = datetime.now()
                self.takeScreenshot(allow_screenshot)
                currentEndTime = datetime.now()
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= False)
                self.stepNumber(stepnum= stepNo)

    
    ## add custom script name calling step
    def csName(self, stepNo: str, testStep: str, custScriptName: str, allow_screenshot: bool):
        ''' Calling Custom Script '''
                
        with allure.step(testStep):
                currentStartTime = datetime.now()
                
                self.takeScreenshot(allow_screenshot)
                currentEndTime = datetime.now()
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= False)
                self.stepNumber(stepnum= stepNo)
    
    
    def getScreenShot(self, stepNo: str, testStep: str, allow_screenshot: bool = True):
        if testStep == '':
             testStep = " Get Screenshot ..."
       
        with allure.step(testStep): 
            currentStartTime = datetime.now() 

            # take step screenshot                  
            self.takeScreenshot(allow_screenshot) 
            
            currentEndTime = datetime.now()
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.stepNumber(stepnum= stepNo)
            self.reportSuccess("Screenshot Taken... ", allow_screenshot)
    
    def isElementPresent(self,stepNo:str,testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool):
        if testStep == '':
             testStep = "Is Element Present -"+ objectN

        with allure.step(testStep): 
            
            
            print("\n Validate Is Element Present --> ",objectN)
            currentStartTime = datetime.now()
        
            try:
                self.waitForPageToBeLoaded()
                if (objectName['accessbiblity_id']):
                    obj = objectName['accessbiblity_id']
                    elements = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj)
                    
                         


                elif (objectName['id']):
                    obj = objectName['id']
                    elements =self.driver.find_element(by=AppiumBy.ID, value= obj)

    
                else:
                    obj = objectName['xpath']
                    elements = self.driver.find_element(by=AppiumBy.XPATH, value= obj)

                
                if elements:
                    currentEndTime=datetime.now()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime=currentStartTime,endTime=currentEndTime,allow_screenshot=allow_screenshot)
                    self.stepNumber(stepNo)
                    self.reportSuccess(objectN+"-- element found ",allow_screenshot)
                    
                    
                else:
                    currentEndTime=datetime.now()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime=currentStartTime,endTime=currentEndTime,allow_screenshot=allow_screenshot)
                    self.stepNumber(stepNo)
                    self.reportFailure(objectN+"-- element is not present on the screen",allow_screenshot)
                    
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure(objectN+" -- element is not present in the page",allow_screenshot)
                


    #search button on mobile keyboard
    def search(self,stepNo:str,testStep:str,expected:str,allow_screenshot:bool):
         try:
              print("in search keyword method")
              with allure.step(testStep):
                   currentStartTime=datetime.now()
                   if self.driver.is_keyboard_shown():
                        self.driver.execute_script("mobile: performEditorAction", {"action": "search"})
                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportSuccess(expected,allow_screenshot)

                   else :
                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportFailure("Key board not visible",allow_screenshot)
         except  :
              print("failed while")
              currentEndTime=datetime.now()
              
              self.takeScreenshot(allow_screenshot)
              self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)     
              self.stepNumber(stepnum=stepNo)
              self.reportFailure("failed to click on search button on keyboard ",allow_screenshot)
    
    
    def enter(self,stepNo:str,testStep:str,expected:str,allow_screenshot:bool):
         try:
              print("in enter keyword method")
              with allure.step(testStep):
                   currentStartTime=datetime.now()
                   if self.driver.is_keyboard_shown():
                        self.driver.press_keycode(66)

                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportSuccess(expected,allow_screenshot)

                   else :
                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportFailure("Key board not visible",allow_screenshot)
         except  :
              print("failed while")
              currentEndTime=datetime.now()
              
              self.takeScreenshot(allow_screenshot)
              self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)     
              self.stepNumber(stepnum=stepNo)
              self.reportFailure("failed to click on enter button on keyboard ",allow_screenshot)
    
    
    def nextInputField(self,stepNo:str,testStep:str,expected:str,allow_screenshot:bool):
         try:
              print("in next keyword method")
              with allure.step(testStep):
                   currentStartTime=datetime.now()
                   if self.driver.is_keyboard_shown():
                        self.driver.press_keycode(66)

                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportSuccess(expected,allow_screenshot)

                   else :
                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportFailure("Key board not visible",allow_screenshot)
         except  :
              print("failed while")
              currentEndTime=datetime.now()
              
              self.takeScreenshot(allow_screenshot)
              self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)     
              self.stepNumber(stepnum=stepNo)
              self.reportFailure("failed to click on next button on keyboard ",allow_screenshot)
    

    
    def previousInputField(self,stepNo:str,testStep:str,expected:str,allow_screenshot:bool):
         try:
              print("in previous keyword method")
              with allure.step(testStep):
                   currentStartTime=datetime.now()
                   if self.driver.is_keyboard_shown():
                        self.driver.press_keycode(66)

                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportSuccess(expected,allow_screenshot)

                   else :
                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportFailure("Key board not visible",allow_screenshot)
         except  :
              print("failed while")
              currentEndTime=datetime.now()
              
              self.takeScreenshot(allow_screenshot)
              self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)     
              self.stepNumber(stepnum=stepNo)
              self.reportFailure("failed to click on previous button on keyboard ",allow_screenshot)
    


    def send(self,stepNo:str,testStep:str,expected:str,allow_screenshot:bool):
         try:
              print("in send keyword method")
              with allure.step(testStep):
                   currentStartTime=datetime.now()
                   if self.driver.is_keyboard_shown():
                        self.driver.press_keycode(66)

                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportSuccess(expected,allow_screenshot)

                   else :
                        currentEndtime=datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime=currentStartTime,endTime=currentEndtime,allow_screenshot=allow_screenshot)
                        self.stepNumber(stepNo)
                        self.reportFailure("Key board not visible",allow_screenshot)
         except  :
              print("failed while")
              currentEndTime=datetime.now()
              
              self.takeScreenshot(allow_screenshot)
              self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)     
              self.stepNumber(stepnum=stepNo)
              self.reportFailure("failed to click on send button on keyboard ",allow_screenshot)
    
    ## perform click action        
    def click(self,stepNo: str, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool):
        element=None
        try:           
            if testStep == '':
                testStep = "Clicking on -"+ objectN
            with allure.step(testStep):   

                print(f"\n Inside Click() function:---- objectName = *{objectN}* parameter is = ",  str(objectName))
                currentStartTime = datetime.now()
                if element is None and objectName['id'] :
                        obj = objectName['id']
                        try:
                            element = self.driver.find_element(by=AppiumBy.ID, value= obj)
                            if element :
                                print("  _____________   Element found by ID   _____________  ")
                        except:
                            element=None
                            print("\n Object Not Found By ID")
                        
                       

                if element is None and objectName['accessbiblity_id'] :
                        try:
                            obj = objectName['accessbiblity_id']
                            element=self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj)
                            #element=self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,value=obj)
                            if element:
                                print("  _____________   Element found by ACCESSIBLITY ID   _____________  ")
                        except:
                             element =None
                             print("\n Object Not Found By Accessiblity Id") 
                        
                        
                
                if element is None and objectName['xpath']:
                        try:
                            obj = objectName['xpath']
                            element = self.driver.find_element(by=AppiumBy.XPATH, value= obj)
                            if element:
                                print("  _____________   Element found by XPATH   _____________   ")                               
                    
                        except:
                             element= None
                             print("\n Object Not Found By XPATH") 
                            
                        

                currentEndTime=datetime.now()
                if element:
                    element.click()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= False)
                    self.stepNumber(stepnum= stepNo)
                    self.reportSuccess(expected,allow_screenshot)
                else:
                    print("Else Part, Element not found for click action... Element- ",element) 
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.stepNumber(stepNo)
                    self.reportFailure("Failed while finding the Object",str(objectName),allow_screenshot)
                    return         
                
        except:
            
            print("Failed while trying to click on:"+ str(objectName))
          
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)     
            self.stepNumber(stepNo)
            self.reportFailure("Failed while trying to click on:"+ str(objectName),allow_screenshot)   
            
    # navigate to URL
    def navigate(self, testStep: str, dataField: str, dataFieldName: str, expected: str, allow_screenshot: bool):
        try:            
            print("\n Navigating to URL: --->",dataField)
            if testStep == '':                 
                testStep = "Navigating to URL: " + dataFieldName
            
            with allure.step(testStep):
                currentStartTime = datetime.now()
                self.driver.get(dataField)
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot)
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                self.reportSuccess(expected, allow_screenshot)
                
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("Failed to Navigate to URL", allow_screenshot)




    def swipe(self,stepNo: str,testStep: str,dataField:str,dataFieldName:str,expected:str,allow_screenshot:bool):
        dataField==tuple(map(int,dataField.split(",")))
        try:
            if testStep == '':
                testStep = "Swipe action"
            
            with allure.step(testStep):

                currentStartTime = datetime.now()
                print("\n Swipe action")
                
                self.driver.swipe(*dataField)
                
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot)
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= False)
                self.stepNumber(stepnum= stepNo)
                self.reportSuccess(expected,allow_screenshot)
        
        except:

            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            print("Failed while trying to swipe coordinates , ",dataField)
            
           
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.stepNumber(stepNo)
            self.reportFailure("Failed while trying to swipe coordinates :"+dataField , allow_screenshot)

    
    ## Type into text field
    def type(self,stepNo:str, testStep: str, objectName: dict, dataField: str, objectN: str, dataFieldName: str, expected: str, allow_screenshot: bool):
        element = None
        dataField = str(dataField) 
        try:
            if testStep == '':
                testStep = "Typing in -> "+ objectN +" with data as -> "+ dataFieldName
            
            with allure.step(testStep):
                print("\n Typing in --> "+ dataField)
                currentStartTime = datetime.now()

                if element is None and objectName['id'] :
                        try:
                            obj = objectName['id']
                            element=self.driver.find_element(by=AppiumBy.ID, value= obj)
                            if element:
                                print("  _____________   Element found by ID   _____________  ")
                        except:
                             element =None
                             print("Object Not Found By Id")


                                

                if element is None and objectName['accessbiblity_id'] :
                        try:
                            obj = objectName['accessbiblity_id']
                            element=self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj)
                            if element:
                                print("  _____________   Element found by ACCESSIBLITY ID   _____________  ")
                        except: 
                            element = None
                            print("\n Object Not Found By Accessiblity Id")

                else:
                        try:
                            obj = objectName['xpath']
                            element=self.driver.find_element(by=AppiumBy.XPATH, value= obj)
                            if element:
                                print("  _____________   Element found by XPATH   _____________  ")
                        except: 
                            element = None
                            print("\n Object Not Found By Xpath")


                        
                currentEndTime = datetime.now()
                       
                        

                if element :
                    element.send_keys(dataField)
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.stepNumber(stepNo)
                    self.reportSuccess(expected,allow_screenshot)

                else:
                    print("Else Part, Element not found for type action... Element- ",element) 
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.stepNumber(stepNo)
                    self.reportFailure("Failed while finding the Object",str(objectName),allow_screenshot)
                    return
        except:
            
            print("Failed while trying to type:"+ str(objectName))
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)     
            self.stepNumber(stepNo)
            self.reportFailure("Failed while trying to type:"+ str(objectName),allow_screenshot)   
            
            

    def waitForPageToBeLoaded(self, testStep: str, expected: str, allow_screenshot: bool):
        if testStep == '':
            testStep = "Wait for page to be loaded"
       
        with allure.step(testStep):
            currentStartTime = datetime.now()
            try:
                i = 1
                while (i != 10):
                    load_status = self.driver.execute_script("return document.readyState")
                    if (load_status == 'complete'):
                        break
                    else:
                        time.sleep(2)
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot)
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                self.reportSuccess("Wait Loaded Successfully",allow_screenshot)
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Failed to load page.",allow_screenshot)







    def validate_isElementVisible(self, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool):
       if testStep == '':
             testStep = ''
       with allure.step(" Is element visible -" + objectN): 
        wait = WebDriverWait(self.driver, 20)
        elementList = []
        currentStartTime = datetime.now()
        
        try:
            self.waitForPageToBeLoaded()
            if (objectName['accessbiblity_id']):
                obj = objectName['accessbiblity_id']
                elementList = wait.until(EC.visibility_of_all_elements_located(by=AppiumBy.ACCESSIBILITY_ID, value= obj))
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot) 
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                self.reportSuccess(expected,allow_screenshot)   #  " -- element is Visisble in the page"  

            elif (objectName[id]):
                obj = objectName['id']
                elementList = wait.until(EC.visibility_of_all_elements_located(by=AppiumBy.ID, value= obj))
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot) 
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot) 
                self.reportSuccess(expected,allow_screenshot)   #  " -- element is Visisble in the page" 

            else:
                obj = objectName['xpath']
                elementList = wait.until(EC.visibility_of_all_elements_located(by=AppiumBy.XPATH, value= obj))
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot)
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                self.reportSuccess(expected,allow_screenshot)
           
            if (len(elementList) == 0):
                return False
            else:
                return True
         
        except:
            self.takeScreenshot(allow_screenshot) 
            self.reportFailure(objectN+" -- element is NOT Visisble in the page",allow_screenshot) 
                



    def validate_getElement(self, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool):
       
       if testStep == '':
             testStep = ''
       with allure.step(" Get element -" + str(objectName["xpath"])): 
        currentStartTime = datetime.now()
        
        element = None
        if (self.validate_isElementPresent(testStep, objectName, objectN, expected) and self.validate_isElementVisible(testStep, objectName, objectN, expected)):
            try:

                if (objectName['accessbiblity_id']):
                    obj = objectName
                    element = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj)
                    currentEndTime = datetime.now()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.reportSuccess(expected,allow_screenshot)    #  " -- element is present in the page"  

                elif (objectName['xpath']):
                    obj = objectName
                    element = self.driver.find_element(by=AppiumBy.XPATH, value= obj)
                    currentEndTime = datetime.now()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.reportSuccess(expected,allow_screenshot)    #  " -- element is present in the page"   

                elif (objectName['id']):
                    obj = objectName
                    element = self.driver.find_element(by=AppiumBy.ID, value= obj)
                    currentEndTime = datetime.now()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.reportSuccess(expected,allow_screenshot)    #  " -- element is present in the page"     

                else:
                    print("XPATH Not Found.")
                    return False
                return element
            except Exception as e:
                self.takeScreenshot(allow_screenshot) 
                self.reportFailure("The element -" +  str(objectName) + " not found",allow_screenshot)
        else:
            self.takeScreenshot(allow_screenshot) 
            self.reportFailure("The element -" +  str(objectName) + " not present/ visible",allow_screenshot)



    """ this keyword is for internal use only (DO NOT PUBLISH AS GLOBAL KEYWORD) """
    def stepNumber(self, stepnum: str):
        try:
                if "_" in stepnum:
                        new_stepnum = stepnum.split("_")
                        stepnum = new_stepnum[0] + " (" +new_stepnum[1] +")"

                with allure.step(stepnum):
                    print(f"Test Step Number = ",stepnum)
                                        
        except Exception as err:
                message = "Failed to note step number: "+stepnum +" due to error="+str(err)
                print(message)
                    
    
    """ this keyword is for internal use only"""
    def takeScreenshot(self, allow_screenshot: bool):
        print("\n Take Screenshot, allow_screenshot=> ",allow_screenshot)
        if allow_screenshot is True:
            allure.attach(self.driver.get_screenshot_as_png(), "Screenshot taken at : " + str(datetime.now()), AttachmentType.PNG)
        
    
    
    """ this keyword is for internal use only"""
    def stepDuration(self, startTime: datetime, endTime: datetime, allow_screenshot: bool):
        try:
                time_diff = endTime - startTime
                str_time_diff = str(time_diff.total_seconds())
                timeValue = str_time_diff[0:3:1]
                with allure.step(timeValue+" seconds"):
                        print(f"Completed in {timeValue} seconds")
                # allure.dynamic.description(f"Completed in {timeValue} seconds")
        
        except Exception as err:
                mesg = "Failed to note step time duration as: "+err
                print(mesg)
                self.logging(mesg, allow_screenshot)
        

    """ this keyword is for internal use only"""
    def reportFailure(self, message: str, allow_screenshot: bool): 
            with allure.step("Report failure --> " +message): 
                self.takeScreenshot(allow_screenshot)
                assert False, message


    """ this keyword is for internal use only"""
    def reportSuccess(self, message: str, allow_screenshot: bool):  
            with allure.step("Report success --> " + message): 
                self.takeScreenshot(allow_screenshot)
                
                self.logging(message, allow_screenshot)
                assert True


    """ this keyword is for internal use only"""
    def logging(self, message: str, allow_screenshot: bool):
        with allure.step("Logging --> "+message): 
            self.logger.info(message) 


    def wait(self, stepNo:str, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
        if testStep == '':
             testStep = " Waiting - 2 sec"
        
        with allure.step(testStep): 
            currentStartTime = datetime.now()
            time.sleep(2)
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)            
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)


    def implicitWait(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = False):
        if testStep == '':
             testStep = "Implicit wait for 3 seconds"
        
        with allure.step(testStep):
            currentStartTime = datetime.now()
            self.driver.implicitly_wait(3)

            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            

    def intervalWait(self, stepNo: str, testStep: str, dataField: str, dataFieldName: str, expected: str, allow_screenshot: bool):
            if testStep == '':
                testStep = "Interval wait for -> "+dataField+" seconds"
                
            print("Interval wait given --", dataField, " seconds") 
            dataField = float(dataField)

            with allure.step(testStep):
                currentStartTime = datetime.now()
                time.sleep(dataField)

                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot)            
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                self.stepNumber(stepnum= stepNo)


    def validate_Title(self, testStep: str, dataField: str, dataFieldName: str, expected: str, allow_screenshot: bool):
        if testStep == '':
             testStep = "Validating URL Title for - " + dataFieldName

        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()
                expectedTitle = dataField
                actualTitle = self.driver.title
                print("Page title ---->",actualTitle)
                if (expectedTitle == actualTitle):
                    currentEndTime = datetime.now()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.reportSuccess(expected, allow_screenshot)  # "Title Validation successful"
                
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Title Validation Failed...Got title as " + actualTitle + " instead of " + expectedTitle, allow_screenshot)
                


    def validate_Login(self, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool):

        if testStep == '':
             testStep = "Validating login...." + objectN

        with allure.step():
            try:
                currentStartTime = datetime.now()
                element = self.validate_getElement(objectName['xpath'], objectN)
                if (element.is_displayed()):  # and dataField == 'Success'
                    currentEndTime = datetime.now()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.reportSuccess(expected,allow_screenshot)  #  "Login Successful"
                    
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Login Failed",allow_screenshot)
                    

    def acceptingAlert(self, testStep: str, expected = "Step Successful", allow_screenshot: bool=True):
       
       if testStep == '':
             testStep = " Accepting alert -"

       with allure.step(testStep): 
        try:
            currentStartTime = datetime.now()
            wait = WebDriverWait(self.driver, 10)
            wait.until(EC.alert_is_present())
            a = self.driver.switch_to.alert
            print(a.text)
            a.accept()
            self.driver.switch_to.default_content()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess(expected, allow_screenshot)
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("Accepting Alert has failed", allow_screenshot)  



    def refresh(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = " Refreshing the page - "

       with allure.step(testStep): 
        try:
            currentStartTime = datetime.now()
            self.driver.refresh() 
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("Page Refreshed", allow_screenshot)  
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("refresh has failed", allow_screenshot) 


    def scrollUp(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
            testStep = " Scroll up - "

       with allure.step(testStep):  
        try:
            currentStartTime = datetime.now()
            ## Get the screen dimensions
            window_size = self.driver.get_window_rect()

            ## Calculate start and end points for the scroll
            start_x = window_size['width'] // 2
            start_y = window_size['height'] - 10  # A bit above the bottom of the screen
            end_x = window_size['width'] // 2
            end_y = 10  # A bit above the top of the screen

            ## Perform the scroll gesture
            touch = ActionChains(self.driver)
            touch.press(x=start_x, y=start_y).move_to(x=end_x, y=end_y).release().perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("scrolling up in page", allow_screenshot)
        except :
            ## Handle exceptions appropriately
            self.takeScreenshot(allow_screenshot)
            self.reportFailure(f"Scroll up has failed",allow_screenshot)


    def scrollDown(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = " Scroll down - "

       with allure.step(testStep): 
        try:
            currentStartTime = datetime.now()
            ## Get the screen dimensions
            window_size = self.driver.get_window_rect()

            ## For scrolling to the bottom
            start_x = window_size['width'] // 2
            start_y = 10  # A bit above the top of the screen
            end_x = window_size['width'] // 2
            end_y = window_size['height'] - 10  # A bit above the bottom of the screen
            
            ## Perform the scroll gesture
            touch = ActionChains(self.driver)
            touch.press(x=start_x, y=start_y).move_to(x=end_x, y=end_y).release().perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("Scrolling to the top of the page",allow_screenshot)

        except :
            ## Handle exceptions appropriately
            self.takeScreenshot(allow_screenshot)
            self.reportFailure(f"Scroll to top has failed",allow_screenshot)




    def uploadingImage(self, testStep: str, objectName: dict, dataField: str, objectN: str, dataFieldName: str, expected: str, allow_screenshot: bool = True):
       print("Uploading function running ----")  

       if testStep == '':
             testStep = "Uploading image - path: "+dataFieldName+ " to location -> "+objectN

       with allure.step(testStep):  
            try:
                currentStartTime = datetime.now()
                infile = os.path.abspath(dataField)
                
                if objectName["id"] != None:
                        obj = objectName["id"]
                        upload_file = self.driver.find_element(by=AppiumBy.ID, value= obj).click()
                        upload_file.send_keys(infile)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)

                elif objectName["accessbiblity_id"] != None:
                        obj = objectName["accessbiblity_id"]
                        upload_file = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj).click()
                        upload_file.send_keys(infile)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)

                else:
                        obj = objectName["xpath"]
                        upload_file = self.driver.find_element(by=AppiumBy.XPATH, value= obj).click()
                        upload_file.send_keys(infile)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)            
                
            except:

                self.takeScreenshot(allow_screenshot)
                self.reportFailure("uploadingImage has failed",allow_screenshot)


    def select(self, testStep: str, objectName: dict, dataField: str, objectN: str, dataFieldName: str, expected: str, allow_screenshot: bool = True):
        dataField = str(dataField)

        if testStep == '':
             testStep = "Select one data from select tag dropown"+ objectN +" with - "+ dataFieldName

        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()
                print(" Inside 'select' funct - parameter: ", str(objectName))

                if objectName["id"] != None:
                        obj = objectName['id']
                        self.driver.find_element(by=AppiumBy.ID, value= obj).send_keys(dataField)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)   
                 
                elif objectName["accessbiblity_id"] != None:
                        obj = objectName['accessbiblity_id']
                        self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj).send_keys(dataField)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)  
                else:
                        obj = objectName['xpath']
                        self.driver.find_element(by=AppiumBy.XPATH, value= obj).send_keys(dataField)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)   
                    
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Failed while trying to select on: "+ dataField +" in: "+  str(objectName),allow_screenshot)   
        

    def pageUp(self, expected = "Step Successful"):
        # with allure.step("Page Down - "):
        try:
            self.driver.execute_script("window.scrollTo(0, 0)")
            self.reportSuccess("Page up iw working")
        except:
            self.takeScreenshot()
            self.reportFailure("PageDown has failed")

    
    def driverClose(self,stepNo: str, testStep: str, expected: str, allow_screenshot: bool = True):
        # if testStep == '':
        #         testStep = "Closing the driver after test execution completion."
        
        # with allure.step(testStep):
        #         currentStartTime = datetime.now()
        #         self.takeScreenshot(allow_screenshot)
        #         self.driver.quit()
                
        #         currentEndTime = datetime.now()
        #         self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
        #         self.reportSuccess(expected, allow_screenshot)
        #self.driver.press_keycode(3)
        self.driver.quit()


    def scrollusingElement(self, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool = True):
        ## Enter the Xpath of the WebElement to which scrolling has to be done

        if testStep == '':
             testStep = "Scrolling to required object-> "+objectN

        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()                 
                if objectName["id"] != None:
                        obj = objectName["id"]
                        self.driver.find_element(by=AppiumBy.ID, value= obj).click()
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)

                elif objectName["accessbiblity_id"] != None:
                        obj = objectName["accessbiblity_id"]
                        self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj).click()
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)

                else:
                        obj = objectName["xpath"]
                        self.driver.find_element(by=AppiumBy.XPATH, value= obj).click()
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)  
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)
                        
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Scrolling to required object has failed --> "+objectN,allow_screenshot)


    def newWindow(self, expected = "Step Successful"):
        # with allure.step("opening  new Window"):
            self.driver.execute_script("window.open('');")
            self.reportSuccess("Opening new window in browser ---")


    def switchWindow(self,dataField):
        # with allure.step("Handling window"):
            self.driver._switch_to.window(self.driver.window_handles[dataField])
            self.reportSuccess("Switching tab")


    def openNewURL(self,dataField,dataName, expected):
        # with allure.step("Handling window---"+ dataName):
            self.driver.get(dataField)
            self.takeScreenshot()
            self.reportSuccess(expected)


    def switchFrame(self,objectName,objectN, expected):
        # with allure.step("Switching the frame " + objectN):
            try:
                frame = self.driver.find_element(by=AppiumBy.ID, value= objectName)
                self.driver.switch_to.frame(frame)
                self.takeScreenshot()  
                self.reportSuccess(expected)
            except:
                self.takeScreenshot()
                self.reportFailure("Switching the frame has failed " + objectName)


    def copy(self, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool = True):
        if testStep == '':
             testStep = "Get text from the page -> " + objectN

        varval.var1.clear()
        with allure.step(testStep):
            try:
                    
                    currentStartTime = datetime.now()  
                    if objectName["id"] != None:
                            obj = objectName["id"]
                            self.driver.find_element(by=AppiumBy.ID, value= obj).click() 
                            currentEndTime = datetime.now()
                            self.takeScreenshot(allow_screenshot) 
                            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                            self.reportSuccess(expected,allow_screenshot)

                    elif objectName["accessbiblity_id"] != None:
                            obj = objectName["accessbiblity_id"]
                            self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj).click()
                            currentEndTime = datetime.now()
                            self.takeScreenshot(allow_screenshot) 
                            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                            self.reportSuccess(expected,allow_screenshot)
                            
                    else:
                            obj = objectName["xpath"]
                            self.driver.find_element(by=AppiumBy.XPATH, value= obj).click()
                            currentEndTime = datetime.now()
                            self.takeScreenshot(allow_screenshot)
                            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                            self.reportSuccess(expected,allow_screenshot)
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Failed to get text from the page -- " +  str(objectName),allow_screenshot)



    def paste(self, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool = True):
        if testStep == '':
             testStep = "Sending OTP to the field: " + objectN
             
        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()  
                if objectName["id"] != None:
                        obj = objectName["id"]
                        self.driver.find_element(by=AppiumBy.ID, value= obj).send_keys(varval.var1[0])
                        self.reportSuccess(expected,allow_screenshot) 
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)  
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)

                elif objectName["accessbiblity_id"] != None:
                        obj = objectName["accessbiblity_id"]
                        self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj).send_keys(varval.var1[0])
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)   
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot) 
                        self.reportSuccess(expected,allow_screenshot)
                else:
                        obj = objectName["xpath"]
                        self.driver.find_element(by=AppiumBy.XPATH, value= obj).send_keys(varval.var1[0])
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot) 
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Sending to the field has failed " +  str(objectName),allow_screenshot)



    def typeint(self, testStep: str, objectName: dict, dataField: str, objectN: str, dataFieldName: str, expected: str, allow_screenshot: bool = True):
        
        dataField = int(dataField)
        
        if testStep == '':
             testStep = "Typing digit value --- "+ objectN +" with - " + dataFieldName

        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()  
                print("entering typeint function ... dataField = ",dataField)
               
                if objectName["id"] != None:
                        obj = objectName["id"]
                        self.driver.find_element(by=AppiumBy.ID, value= obj).send_keys(dataField)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot) 
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)  
                        self.reportSuccess(expected,allow_screenshot)

                elif objectName["accessbiblity_id"] != None:
                        obj = objectName["accessbiblity_id"]
                        self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj).send_keys(dataField)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)  
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot) 
                        self.reportSuccess(expected,allow_screenshot)
    
                        
                else:
                        obj = objectName["xpath"]
                        self.driver.find_element(by=AppiumBy.XPATH, value= obj).send_keys(dataField)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot) 
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Failed while trying to type: "+ dataField +" in: "+  str(objectName),allow_screenshot) 


    def validate_url(self, testStep: str, dataField: str, dataFieldName: str, expected: str, allow_screenshot: bool = True):
        print("expected result - ", expected)

        if testStep == '':
             testStep = "Validating URL: "+dataFieldName

        with allure.step(testStep):
            currentStartTime = datetime.now()  
            expectedurl = (dataField)
            actualurl = self.driver.current_url
            if (expectedurl == actualurl):
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot)
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                self.reportSuccess(expected,allow_screenshot)
            else:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("URL Validation Failed...Got title as " + actualurl + " instead of " + expectedurl, allow_screenshot)
                


    def validate_content(self, testStep: str, objectName: dict, dataField: str, objectN: str, 
                         dataFieldName: str, expected: str, allow_screenshot: bool = True):
        
        if testStep == '':
             testStep = "Validation of contents in -> " + objectN + " for -> " + dataFieldName

        with allure.step(testStep):
                currentStartTime = datetime.now()  
                
                if objectName["id"] != None:
                        obj = objectName["id"]
                        item = self.driver.find_element(by=AppiumBy.ID, value= obj).text

                elif objectName["accessbiblity_id"] != None:
                        obj = objectName["accessbiblity_id"]
                        item = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj).text
                        
                else:
                        obj = objectName["xpath"]
                        item = self.driver.find_element(by=AppiumBy.XPATH, value= obj).text
                        
                print(dataField,"\n content validation of email is.....", str(item))
                if str(item) == str(dataField):
                    currentEndTime = datetime.now()
                    self.takeScreenshot(allow_screenshot)
                    self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                    self.reportSuccess(expected,allow_screenshot)
  
                else:
                    self.takeScreenshot(allow_screenshot)
                    self.reportFailure("content Validation Failed...",allow_screenshot)
                    



    def validate_checkbox(self, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool = True):

        if testStep == '':
             testStep = "Selecting the checkbox -> "+ objectN

        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()  
                if objectName["id"] != None:
                        obj = objectName["id"]
                        box = self.driver.find_element(by=AppiumBy.ID, value= obj)
                        checkbox = box.is_selected()
                        print(checkbox)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)

                elif objectName["accessbiblity_id"] != None:
                        obj = objectName["accessbiblity_id"]
                        box = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj)
                        checkbox = box.is_selected()
                        print(checkbox)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)
                        
                else:
                        obj = objectName["xpath"]
                        box = self.driver.find_element(by=AppiumBy.XPATH, value= obj)
                        checkbox = box.is_selected()
                        print(checkbox)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)
                
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Checkbox is not selected--" + objectN,allow_screenshot)
                



    def validate_radiobutton(self, testStep: str, objectName: dict, objectN: str, expected: str, allow_screenshot: bool = True):

        if testStep == '':
             testStep = "Selecting the checkbox -> " + objectN

        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()  
                if objectName["id"] != None:
                        obj = objectName["id"]
                        radio = self.driver.find_element(by=AppiumBy.ID, value= obj)
                        radio_button = radio.is_enabled()
                        print(radio_button)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)

                elif objectName["accessbiblity_id"] != None:
                        obj = objectName["accessbiblity_id"]
                        radio = self.driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value= obj)
                        radio_button = radio.is_enabled()
                        print(radio_button)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)
                        
                else:
                        obj = objectName["xpath"]
                        radio = self.driver.find_element(by=AppiumBy.XPATH, value= obj)
                        radio_button = radio.is_enabled()
                        print(radio_button)
                        currentEndTime = datetime.now()
                        self.takeScreenshot(allow_screenshot)
                        self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                        self.reportSuccess(expected,allow_screenshot)
                
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Checkbox is not selected--" + objectN,allow_screenshot)







    def navigateBack(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       if testStep == '':
             testStep = "Navigating to the previous page"

       with allure.step(testStep): 
        try:
            currentStartTime = datetime.now()  
            self.driver.back() 
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("navigated to the previous page", allow_screenshot)  
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("navigation to the previous page has failed", allow_screenshot)          



    def navigateForward(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       if testStep == '':
             testStep = "Navigating to the next page"

       with allure.step(testStep): 
        try:
            currentStartTime = datetime.now()  
            self.driver.forward() 
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.reportSuccess("forwarded the page", allow_screenshot)  
        except:
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportFailure("forwarding has failed", allow_screenshot)



    
    def submit(self, testStep: str, expected = "Submit Successful", allow_screenshot: bool = True):

        if testStep == '':
             testStep = "Submitting -"

        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()  
                action =ActionChains(self.driver) 
                self.takeScreenshot(allow_screenshot)
                action.send_keys(Keys.ENTER).perform() 
                currentEndTime = datetime.now() 
                self.takeScreenshot(allow_screenshot) 
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)             
                self.reportSuccess("Submitted", allow_screenshot)
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("Submit has failed", allow_screenshot)


    def dropDown(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = "Drop down menu - "

       with allure.step(testStep): 
        try:
            currentStartTime = datetime.now()  
            action =ActionChains(self.driver) 
            self.takeScreenshot(allow_screenshot)
            action.send_keys(Keys.ARROW_DOWN+Keys.ENTER).perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("DropDown menu", allow_screenshot)
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("dropDown has failed", allow_screenshot)   

    def moveNext(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = "Move to next -> "

       with allure.step(testStep): 
        try:
            currentStartTime = datetime.now()  
            action =ActionChains(self.driver)   
            action.send_keys(Keys.TAB).perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("move to next element", allow_screenshot)
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("moveNext has failed", allow_screenshot)  


    def movePrevious(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = " Move to previous page -> "

       with allure.step(testStep):  
        try:
            currentStartTime = datetime.now()  
            action =ActionChains(self.driver) 
            action.send_keys(Keys.LEFT_SHIFT+Keys.TAB).perform() 
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("move previous is working", allow_screenshot)  
            
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("movePrevious has failed", allow_screenshot)


    def clearText(self, testStep: str, dataField: str, dataFieldName: str, expected: str, allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = " Deleting the text-> "+dataFieldName

       with allure.step(testStep):  
        try:
            currentStartTime = datetime.now()  
            print("\nDeleting text --> ",dataFieldName)
            num = len(dataField)
            dataField=str(dataField)
            action=ActionChains(self.driver)
            action.send_keys(Keys.END).perform()
            if num == 0:
                pass
            else:
                for i in range(num):
                    action.send_keys(Keys.clearText).perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess(expected, allow_screenshot)
        except:
             self.takeScreenshot(allow_screenshot)
             self.reportFailure("deleteText has failed --> "+dataFieldName, allow_screenshot)


    
    def deleteText(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = " Deleting the text-> "

       with allure.step(testStep):
        try:
            currentStartTime = datetime.now()  
            action=ActionChains(self.driver)
            action.key_down(Keys.CONTROL).send_keys('A').key_up(Keys.CONTROL).perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            action.send_keys(Keys.BACK_SPACE).perform()
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("Element deleted", allow_screenshot)
        except:
             self.takeScreenshot(allow_screenshot)
             self.reportFailure("deleteText has failed --> ", allow_screenshot)

    
    def selectText(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
        if testStep == '':
             testStep = "Selecting the text -> "

        with allure.step(testStep): 
            try:
                currentStartTime = datetime.now()  
                action=ActionChains(self.driver) 
                action.key_down(Keys.CONTROL).send_keys('A').key_up(Keys.CONTROL).perform()
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot)
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                self.reportSuccess("Element Selected", allow_screenshot)
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("selectText has failed", allow_screenshot)


    def drag_and_drop(self, testStep: str, objectName: list[dict], objectN: str, expected: str, allow_screenshot: bool = True):

        if testStep == '':
             testStep = "Drag and drop - "+str(objectN)

        with allure.step(testStep):
            try:
                currentStartTime = datetime.now()  
                
                xpath1 = objectName[0]
                
                ## get source element
                source_element = self.driver.find_element(AppiumBy.XPATH, xpath1['xpath'])

                xpath2 = objectName[1]                
                
                ## get target element
                target_element = self.driver.find_element(AppiumBy.XPATH, xpath2['xpath'])

                ## create action chain object
                action = ActionChains(self.driver)
                
                ## drag and drop the item
                action.drag_and_drop(source_element, target_element)
                
                ## perform the operation
                action.perform()
                
                currentEndTime = datetime.now()
                self.takeScreenshot(allow_screenshot)
                self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
                self.reportSuccess(expected,allow_screenshot)
            except:
                self.takeScreenshot(allow_screenshot)
                self.reportFailure("draga nd drop is failed",allow_screenshot)

    #**************************************New Keywords************************************************************************************


    def arrowDown(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = "Perform Arrow down - "

       with allure.step(testStep):  
        try:
            currentStartTime = datetime.now()  
            action =ActionChains(self.driver)
            action.send_keys(Keys.ARROW_DOWN).perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("arrowDown is working", allow_screenshot)
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("arrowDown has failed", allow_screenshot)
            


    def arrowUp(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       
       if testStep == '':
             testStep = "Perform Arrow Up - "

       with allure.step(testStep):  
        try:
            currentStartTime = datetime.now()  
            action =ActionChains(self.driver)
            action.send_keys(Keys.ARROW_UP).perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("arrowUp is working", allow_screenshot)
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("arrowUp has failed", allow_screenshot)
            


    def arrowLeft(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       if testStep == '':
             testStep = "Perform Arrow Left - "

       with allure.step(testStep):  
        try:
            currentStartTime = datetime.now()  
            action =ActionChains(self.driver)
            action.send_keys(Keys.ARROW_LEFT).perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("arrowLeft is working", allow_screenshot)
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("arrowLeft has failed", allow_screenshot)



    def arrowRight(self, testStep: str, expected = "Step Successful", allow_screenshot: bool = True):
       if testStep == '':
             testStep = "Perform Arrow Right - "

       with allure.step(testStep):  
        try:
            currentStartTime = datetime.now()  
            action =ActionChains(self.driver)
            action.send_keys(Keys.ARROW_RIGHT).perform()
            currentEndTime = datetime.now()
            self.takeScreenshot(allow_screenshot)
            self.stepDuration(startTime= currentStartTime, endTime= currentEndTime, allow_screenshot= allow_screenshot)
            self.reportSuccess("arrowRight is working", allow_screenshot)
        except:
            self.takeScreenshot(allow_screenshot)
            self.reportFailure("arrowRight has failed", allow_screenshot) 


    def MouseHover(self, objectName,objectN, expected):
        # with allure.step("MouseHovering on -"+ objectN):
            try:
                print("parameter is",objectName)
                action =ActionChains(self.driver)
                action.move_to_element(self.driver.find_element(By.XPATH, objectName)).perform()
                self.takeScreenshot()
                if expected == '':
                    expected = "MouseHover is Working"
                else: 
                    pass
                self.reportSuccess(expected)
                
            except:
                self.takeScreenshot()
                self.reportFailure("Failed while trying to MouseHover on:"+ objectName) 



  



#######################################  UNDER CONSIDERATION  #######################################

    def color(self, objectName, dataField, objectN, dataName, expected):
 
      dataField = str(dataField)
      with allure.step("select the color"+objectN+"with-"+dataName):
        try:
           act = ActionChains(self.driver)
           elem = self.driver.find_element(By.XPATH, objectName)
           elem.clear()
           elem.send_keys(dataField)
           act.click(elem).perform() 
           self.reportSuccess(expected)       
        except:
           self.takeScreenshot()
           self.reportFailure("Failed while trying to select on: "+ dataField +" in: "+ objectName)

    


################################ NEW KEYWORDS #######################################

    def keydownaction(self,objectName,objectN,expected):
        try:
            input_element = self.driver.find_element(by=AppiumBy.ID, value= objectName)
            ActionChains(self.driver).tap(input_element).perform()
            shift_key_action = ActionChains(self.driver)
            shift_key_action.key_down("Shift")
            shift_key_action.perform()
            self.reportSuccess(expected)
        except:
            self.takeScreenshot()
            self.reportFailure("Failed while trying to key action on:"+ objectName)


                

    def keyupaction(self,objectName,objectN,expected):
        try:
            input_element = self.driver.find_element(by=AppiumBy.ID, value= objectName)
            ActionChains(self.driver).tap(input_element).perform()

            shift_key_action = ActionChains(self.driver)
            shift_key_action.key_up("Shift")
            shift_key_action.perform()

            self.reportSuccess(expected)
        except:
            self.takeScreenshot()
            self.reportFailure("Failed while trying to key action on:"+ objectName)


# --------------------------------coordinates----------------------------

    def pointermove(self, expected = "Step Successful"):
        try:
            touch = ActionChains(self.driver)
            
            touch.press(x=200, y=300)  # Press at coordinates (200, 300)
            touch.wait(500)  # Wait for 500 milliseconds (optional)
            touch.move_to(x=300, y=400)  # Move to coordinates (300, 400) (optional)
            touch.release() 
            touch.perform()  

            self.reportSuccess("navigated to the previous page")  
        except:
            self.takeScreenshot()
            self.reportFailure("navigation to the previous page has failed")  
            touch = ActionChains(driver)


    def pointerDownAction(self ,expected ="Step Succesful"):
        try:
            downaction = ActionChains(self.driver)
            ActionChains.pointer_down(x=200, y=300)
            downaction.perform()
            self.reportSuccess("PointerDownAction is working")
        except:
            self.takeScreenshot()
            self.reportFailure("PointerDownAction has failed")  


    def pointerUpAction(self ,expected ="Step Succesful"):
        try:
            downaction = ActionChains(self.driver)
            ActionChains.pointer_up(x=200, y=300)
            downaction.perform()
            self.reportSuccess("PointerUpAction is working")
        except:
            self.takeScreenshot()
            self.reportFailure("PointerUpAction has failed")