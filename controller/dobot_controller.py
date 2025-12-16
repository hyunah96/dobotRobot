import controller.DobotDllType as dType
import json


# action_name = {
#     '로봇팔_상부_비전카메라_감지포인트로_이동' : (192.1238, -97.0634, 97.4722, 3.8986),
#     #'상부_첫번째_센서' : (201.6373, -21.0545, 173.0245, -61.8809),
#     '상부' : (206, 54, 144, 3.8986)
# }


class DOBOTController:
    def __init__(self,port,baudrate):
        self.api = None
        self.state = None
        self.DOBOT_SERIAL_PORT = port
        self.baudrate = baudrate
                
    def connect(self):
        try:
            self.api = dType.load()
            print("self.api : ", self.api)
            self.state = dType.ConnectDobot(self.api, self.DOBOT_SERIAL_PORT, self.baudrate)[0]
            if self.state == dType.DobotConnect.DobotConnect_NoError:
                print("dobot connect2 성공")
                return True
        except Exception as ex:
            print("dobot connect 실패" , ex)
            return False
        
    def disconnect(self):
        try:
            if self.state == dType.DobotConnect.DobotConnect_NoError:
                dType.SetQueuedCmdStopExec(self.api)
                dType.DisconnectDobot(self.api)
                print("dobot disconnect 성공")
        except Exception as ex:
            print("dobot disconnect 실패", ex)
            

    # 홈 포인트 이동 (초기화/리셋)
    def init_robot(self):
        print("init_robot")
        if self.api:
            try:
                dType.SetHOMECmdEx(self.api, 0, 1) # 공장 초기 설정으로 이동
                dType.SetQueuedCmdClear(self.api)   # 큐 초기화
                dType.SetQueuedCmdStartExec(self.api) # 큐 실행
            except Exception as ex:
                print("init_robot 예외 ", ex)
        else:
            print("else")

    def move_to(self,action):
        
        print("탔다")
        #x,y,z,r = action_name[action]
        #print("xyzr" ,x,y,z,r)
        print("move_to action? ",action)
        #SetPTPCmdEx PTP(Point-to-Point) 이동 명령
        #맨 뒤 숫자 의미: 명령을 Dobot의 큐에 넣어서 순차 실행
        try:
            dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVLXYZMode, x, y, z, r, 1)
            #dType.SetQueuedCmdStartExec(self.api)
        except Exception as ex:
            print("move_to 예외",ex)


    # 기존 코드 
    # 상부 첫번째 센서
    # def move_to_test(self):
            
    #     print("move_to_test 탔다")
    #     #x,y,z,r = action_name[action]
        
    #     #print("xyzr" ,x,y,z,r)
    #     #print("move_to action? ",action)
    #     #SetPTPCmdEx PTP(Point-to-Point) 이동 명령
    #     #맨 뒤 숫자 의미: 명령을 Dobot의 큐에 넣어서 순차 실행
    #     try:
    #         #dType.SetQueuedCmdStartExec(self.api)
    #         dType.SetQueuedCmdClear(self.api)   # 큐 초기화
            
    #         dType.SetQueuedCmdStartExec(self.api) # 큐 실행
    #         print("큐 실행 시작")

    #         #dType.SetHOMECmdEx(self.api, 0, 1) # 공장 초기 설정으로 이동

    #         x,y,z,r = 163.8686, -148.2805, 144.8328, -52.1376
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #1

    #         x,y,z,r = 203.0241, -229.8569, 90.5732, -58.5435
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #2

    #         dType.SetEndEffectorSuctionCup(self.api,1,1)

    #         x,y,z,r = 203.3864, -229.1348, 73.9103, -58.5435
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #3

    #         x,y,z,r = 155.3433, -194.4516, 153.1583, -61.3758
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #4

    #         x,y,z,r = 220.449, -31.3744, 159.7096, -58.1824
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #5

    #         x,y,z,r = 203.4046, -26.8423, 71.528, -57.6
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #6

    #         x,y,z,r = 220.449, -31.3744, 159.7096, -58.1824
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #7
            
    #         x,y,z,r = 209.772, 89.1702, 148.3289, -50.0291
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #8

    #         x,y,z,r = 207.1181, 97.6964, 62.3669, -56.1254
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #9

    #         dType.SetEndEffectorSuctionCup(self.api,1,0) # 석션컵 OFF

    #         x,y,z,r = 209.5985, 99.2217, 160.5708, -47.7262
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #10

    #         x,y,z,r = 228.5867, -17.7775, 141.511, -77.5056
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x, y, z, r, 1) #11

    #         #dType.SetQueuedCmdStartExec(self.api)
    #     except Exception as ex:
    #         print("move_to 예외 ",ex)

    # 상부 첫번째 센서
    def firstSensor(self):
    #def test_move(self):
        try:
            json_path = "points.json"

            # JSON 파일 로드
            with open(json_path, "r", encoding="utf-8") as f:
                config = json.load(f)
         
            # move_to_test 리스트 불러오기
            steps = config.get("firstSensor", [])

            dType.SetQueuedCmdClear(self.api)   # 큐 초기화
            dType.SetQueuedCmdStartExec(self.api) # 큐 실행
            print("큐 실행 시작")

            for step in steps:
                type = step.get("type")
                print("type ? " + type)
                if type == "move":
                    x = step["x"]
                    y = step["y"]
                    z = step["z"]
                    r = step["r"]
                    print("x ? " , x)
                    print("y ? " , y)
                    print("z ? " , z)
                    print("r ? " , r)

                    dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r,1)

                if type == "suction":
                    print("type ? " + type)
                    value = step["value"]
                    #print("value type ? ", type(value))
                    dType.SetEndEffectorSuctionCup(self.api,1,value)

        except Exception as ex:
            print("move_to 예외 ",ex)

                    
       



    # # 상부 불량 포인트로 이동
    # def move_to_test2(self):
    #     try:
    #         #dType.SetQueuedCmdStartExec(self.api)
    #         dType.SetQueuedCmdClear(self.api)   # 큐 초기화
    #         dType.SetQueuedCmdStartExec(self.api) # 큐 실행
    #         print("큐 실행 시작")

    #         x,y,z,r = 228.5867, -17.7775, 141.511, -77.5056
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r, 1) #1

    #         x,y,z,r = 209.9747, 105.1612, 140.5246, -46.4556
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r, 1) #2

    #         x,y,z,r = 206.9319, 100.5465, 62.1846, -47.1438
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r, 1) #3

    #         dType.SetEndEffectorSuctionCup(self.api,1,1)  # 석션컵 ON

    #         x,y,z,r = 213.8105, 100.25, 144.0197, -47.938
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r, 1) #4

    #         x,y,z,r = 46.5847, -194.0389, 147.7741, -140.0967
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r, 1) #5

    #         x,y,z,r = 43.097, -281.3492, -12.5014, -144.8878
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r, 1) #6

    #         dType.SetEndEffectorSuctionCup(self.api,1,0) # 석션컵 OFF

    #         x,y,z,r = 29.6419, -265.1222, 131.3182, -147.2172
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r, 1) #7

    #         x,y,z,r = 215.7646, -5.8826, 160.8645, -65.1584
    #         dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r, 1) #8

    #     except Exception as ex:
    #         print("move_to_test2 예외 " , ex)


    # 상부 불량
    def upperNG(self):
        try:
            json_path = "points.json"
            # JSON 파일 로드
            with open(json_path, "r", encoding="utf-8") as f:
                config = json.load(f)
    
            # move_to_test 리스트 불러오기
            steps = config.get("upperNG", [])

            dType.SetQueuedCmdClear(self.api)   # 큐 초기화
            dType.SetQueuedCmdStartExec(self.api) # 큐 실행
            print("큐 실행 시작")

            for step in steps:
                type = step.get("type")
                print("type ? " + type)
                if type == "move":
                    x = step["x"]
                    y = step["y"]
                    z = step["z"]
                    r = step["r"]
                    print("x ? " , x)
                    print("y ? " , y)
                    print("z ? " , z)
                    print("r ? " , r)

                    dType.SetPTPCmdEx(self.api, dType.PTPMode.PTPMOVJXYZMode, x,y,z,r,1)

                if type == "suction":
                    print("type ? " + type)
                    value = step["value"]
                    #print("type ? " + value)
                    dType.SetEndEffectorSuctionCup(self.api,1,value)
        except Exception as ex:
            print("move_to 예외 ",ex)






        
        
    
