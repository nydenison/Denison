
import logging
logging.basicConfig(filename="denis.log", level=logging.INFO)
def log(msg):
    print(msg)
    logging.info(msg)
