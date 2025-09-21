#!/bin/sh

echo "\n\n"### env vars
echo "_CONDOR_CONDOR_HOST=$_CONDOR_CONDOR_HOST"
echo "_CONDOR_COLLECTOR_HOST=$_CONDOR_COLLECTOR_HOST"
echo "_CONDOR_SCHEDD_HOST=$_CONDOR_SCHEDD_HOST"

echo "\n\n### condor_token_list:"
condor_token_list


echo "\n\n### condor_status for Schedd:"
condor_status -schedd -af Name MyAddress


echo "\n\n### condor_q:"
condor_q


echo "\n\n### Can't submit jobs:"
condor_submit /opt/submit_test_script


echo "\n\n### Inluding with IDTOKENS forced:"
_CONDOR_SEC_CLIENT_AUTHENTICATION_METHODS=IDTOKENS condor_submit /opt/submit_test_script

