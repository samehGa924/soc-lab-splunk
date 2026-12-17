# Incident Triage Notes

## Scenario

The sample dataset contains several failed authentication events from a single source IP followed by a successful login.

## Initial Observations

- Source: `10.10.10.21`
- Account: `alex`
- Multiple failures occur within a short period.
- A successful authentication follows the failures.

## Triage Questions

1. Is the source IP expected for this account?
2. Was the successful login performed by the legitimate user?
3. Are there additional events from the same source?
4. Did the account access sensitive resources after authentication?
5. Should the account be temporarily protected according to the organization's incident-response procedure?

## Severity

For this educational scenario, treat the event as **suspicious and requiring investigation**, not as confirmed compromise.

## Recommended Investigation

Correlate authentication events with endpoint, process, network, and privilege-change logs before reaching a conclusion.
