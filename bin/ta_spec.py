"""API description of this add-on, read by ta_core."""
ADDON = "TA-checkmarx_one_for_splunk"
ROOT = "ta_checkmarx_one_for_splunk"
STREAMS = {'checkmarx_one_audit': {'sourcetype': 'checkmarx:audit',
                         'spec': {'url': '{url}/api/audit-events/',
                                  'headers': {'Authorization': 'Bearer {token}',
                                              'Accept': 'application/json; version=1.0'},
                                  'records': 'events',
                                  'time': 'eventDate',
                                  'id': 'eventID',
                                  'start': ('startDate', 'iso'),
                                  'end': ('endDate', 'iso'),
                                  'page': {'type': 'offset',
                                           'param': 'offset',
                                           'size_param': 'limit',
                                           'size': 1000},
                                  'token': {'url': '{iam_url}/auth/realms/{tenant}/protocol/openid-connect/token',
                                            'data': {'grant_type': 'refresh_token',
                                                     'client_id': 'ast-app',
                                                     'refresh_token': '{api_token}'},
                                            'field': 'access_token',
                                            'ttl': 240}}}}
