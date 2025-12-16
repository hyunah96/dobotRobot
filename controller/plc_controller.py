import pymcprotocol as protocol
import time
PLC_IP = "192.168.3.10"
PLC_PORT = 5026



# 상부 로봇 작동 완료했을때 PLC에게 보내는 완료 트리거 신호
DONE_ADDRESS = 'M1506'

# 상부 로봇 불량 포인트로 이동후 PLC에게 보내는 완료 트리거 신호
DONE_ADDRESS2 = "M1520"
class PLCController:

    def __init__(self):
        self.plc = protocol.Type3E()
        self.ip = PLC_IP
        self.port = PLC_PORT

    
    def connect(self):
        try:
            self.plc.connect(self.ip, self.port)
            if self.plc._is_connected:
                print("PLC 연결 성공" , self.plc._is_connected)
                return True
        except Exception as ex:
            print("PLC 연결 실패", ex)
            return False 

    def disconnect(self):
        try:
            self.plc.close()
            print("disconnect")
        except Exception as ex:
            print("disconnect 예외", ex)

    def read_loop(self,dobot):
        print("read_loop")
        #while True:
        while self.plc._is_connected:
                try:
                    time.sleep(1)
                    print("read_loop try 부분")
                    M505 = self.plc.batchread_bitunits("M505",1)[0]
                    M510 = self.plc.batchread_bitunits("M20",1)[0] 

                    if M505 == 1:
                        print("M505 == 1")
                        # 상부 첫번째 센서
                        #dobot.firstSensor()
                        dobot.firstSensor()
                        #self.plc.batchwrite_wordunits(DONE_ADDRESS,[1])
                        self.plc.batchwrite_bitunits(DONE_ADDRESS,[1])
                        time.sleep(3)
                        M505 = 0
                        #print("M505 == 0 ? ", M505)

                    # if M505_0 == 0:
                    #      print("M505_0 == 0 ? ", M505_0)

                    if M505 == 0:
                         print("M505 == 0") 
                         
                    if M510 == 1:
                            print("M510 == 1")
                            # 상부 불량 
                            dobot.upperNG()
                            time.sleep(3)
                            M510 = 0
                            self.plc.batchwrite_bitunits(DONE_ADDRESS2,[1])
                            print("M510 == 0 ? ", M510)
                            
                            
                except Exception as ex:
                    print("연결 상태 " , self.plc._is_connected)
                    print("read_loop 에러 ", ex)
                    self.plc.close()
                

            
