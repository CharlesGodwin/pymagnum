__lazy_modules__ = ["datetime"]

from copy import deepcopy
from datetime import datetime, timezone

from magnum import *

class ACLDDevice:
    def __init__(self, trace=False):
        # self.trace = trace
        self.trace = True # force packet dump
        self.data = {}
        self.deviceData = {}
        self.deviceData["device"] = ACLD
        self.deviceData["data"] = self.data
        if self.trace:
            self.data["trace"]  = []
        self.data["revision"] = str("0.0")

    def parse(self, packet):
        packetType = packet[0]
        unpacked = packet[2]
        if self.trace:
            self.data["trace"].append((packetType, packet[1].hex().upper()))
            self.data["trace"]=list(set(self.data["trace"]))
            self.data['timestamp'] = datetime.now(timezone.utc).replace(microsecond=0).astimezone().isoformat()
        # if packetType == ACLD_D1:
        #     pass

    def getDevice(self):
        device = deepcopy(self.deviceData)
        if self.trace:
            self.data["trace"]  = []
        return device
