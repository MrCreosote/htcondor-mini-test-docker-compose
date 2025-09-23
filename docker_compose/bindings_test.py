
import os
import traceback

print("\n\n### collector host from env:", os.environ["_CONDOR_COLLECTOR_HOST"])

import htcondor2

print("\n\n### collector host in htcondor.param:", htcondor2.param["COLLECTOR_HOST"])

try:
    htcondor2.Schedd()
except:
    print("\n\n### htcondor2.Schedd() failed:")
    traceback.print_exc()

try:
    collector = htcondor2.Collector()
    collector.locate(htcondor2.DaemonTypes.Schedd)
except:
    print("\n\n### no arg collector failed:")
    traceback.print_exc()

collector = htcondor2.Collector(htcondor2.param["COLLECTOR_HOST"])
schedd_ad = collector.locate(htcondor2.DaemonTypes.Schedd)
schedd = htcondor2.Schedd(schedd_ad)
sub = htcondor2.Submit({
    "executable": "/bin/sleep",
    "initialdir": "/tmp",
    "arguments": "30",
    "output": "/tmp/sleep.out",
    "error": "/tmp/sleep.err",
    "log": "/tmp/sleep.log",
})
clid = schedd.submit(sub)
print("\n\n### explicit collector host passed: cluster id = ", clid.cluster())
