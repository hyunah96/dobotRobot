from .plc_controller import PLCController
from controller.dobot_controller import DOBOTController
from communication.communication_manager import CommunicationManager






plc = PLCController()
dobot = DOBOTController(port='COM3',baudrate=115200) #원래는 com4
comm = CommunicationManager(dobot)
def main():
    print("main")
    if plc.connect():
        if dobot.connect():
            print("상부 두봇 연결")
        if dobot.api:
            plc.read_loop(dobot)
            #dobot.init_robot()
            #comm.start_thread()
            #if comm.worker_thread():
                
            #dobot.move_to_test()


if __name__ == "__main__":
    main()