from scapy.all import *
interface = 'wlan0'
probeReqs = []


def sniffit(p):

    if p.haslayer(Dot11ProbeReq):
        netname = p.getlayer(Dot11ProbeReq).info

        if netname not in probeReqs:
            probeReqs.append(netname)
            print('[+] Detected New Probe Request: ' + netname)

sniff(iface = interface, prn = sniffit)

