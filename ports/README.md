# Checkmarx One: Microsoft Sentinel, Google SecOps and Elastic

The same data source as the Splunk add-on of this repository, for three other platforms.

| Platform | What is here |
|---|---|
| Microsoft Sentinel | `sentinel/Solutions/Checkmarx One`: CCF connector, 1 parser(s), 2 analytic rules, 1 hunting query |
| Google SecOps | `google-secops/checkmarx_one`: response integration (Ping, Search Audit Events) |
| Elastic | already submitted: [elastic/integrations#23181](https://github.com/elastic/integrations/pull/23181) |

**Not tested on a real Checkmarx One account, Sentinel workspace or SecOps instance yet.** The checks below ran offline.

## What became of the Splunk add-on

| Splunk | Microsoft Sentinel |
|---|---|
| Input and source type `checkmarx:audit` | Table `CheckmarxOne_Audit_CL`, filled by the CCF connector |
| CIM mapping (Change, Authentication) | Parsers `CheckmarxOneAuditEvent`, with ASIM-style field names |
| Encrypted account | Secure parameters of the connector |
| Proxy, log level | Dropped: the collection runs in Azure |
| Position in the KV store | Dropped: Sentinel keeps the time window |

Detections are new, the add-on had none:

- **Repeated sign-in failures** (Medium): At least 10 failed sign-ins for one account in one hour.
- **Mass triage of scan results** (Medium): One account changed the severity or state of at least 50 findings in one hour. Findings can be hidden this way before a release.

## Checks

| Check | Result |
|---|---|
| Azure-Sentinel local validation (39 checks or more) | no failure; the .NET tests were skipped, no .NET here |
| KQL of the transforms, parsers, rules and hunting queries, with the Kusto language service | no error |
| ARM-TTK, run by the V3.1 packager | 50 passed, 0 failed |
| Google `mp validate` | 23 of 23 |
| Google `mp test`, with a simulated API (429, paging, wrong credentials) | all passed |

The packager looks up the Microsoft catalogue, which was not reachable. A new solution has no entry there, so the lookup was answered with an empty list.

## Limits

- The Splunk add-on signs in with an API key (refresh token). The Sentinel connector and the Google integration use an OAuth client instead (client credentials).
- Elastic: already submitted, elastic/integrations#23181.

## Send upstream

1. **Sentinel**: copy `sentinel/` over a fork of Azure/Azure-Sentinel, add `CheckmarxOneCCF` to `.script/tests/detectionTemplateSchemaValidation/ValidConnectorIds.json`, open the pull request. `publisherId` in `SolutionMetadata.json` must be the one of your Partner Center account.
2. **Google**: copy `google-secops/checkmarx_one` to `content/response_integrations/third_party/community/` in a fork of chronicle/content-hub, sign the Google CLA, open the pull request.

Checkmarx One is a trademark of its owner. These ports are not affiliated with or endorsed by Checkmarx One, Microsoft, Google or Elastic.

Author: Ali Zemour (ali.zemour@gmail.com)
