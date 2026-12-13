"""Run Node client against an actual temporary synthetic loopback server."""
import os
import subprocess
import threading
from pathlib import Path

from tools.central_transport import RehearsalServer


def main():
    with RehearsalServer() as server:
        worker=threading.Thread(target=server.serve_forever,daemon=True)
        worker.start()
        env=os.environ | {'MOTOR_QA_PORT':str(server.server_port),
                          'MOTOR_QA_DGE':server.issue('SYN-DGE-PRA'),
                          'MOTOR_QA_CCA':server.issue('SYN-CONSELHO')}
        try:
            subprocess.run(['node',str(Path(__file__).with_name('consumer_bridge_wire.cjs'))],
                           env=env,check=True,timeout=30)
        finally:
            server.shutdown()
            worker.join(timeout=3)


if __name__ == '__main__':main()
