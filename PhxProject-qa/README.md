# PhxProject QA

**Pavithran Selvaraj** · Python · Selenium WebDriver · pytest · Page Object Model

I automated a scheduling workflow from sign-in and workspace selection to opening a client profile. I separated the Selenium page objects from the pytest assertions, built reusable browser fixtures and used explicit waits to navigate an open Shadow DOM menu. The tests check that the correct record opens when two clients share a surname and that a failed search clears the previous profile.

This is a self-contained portfolio adaptation. It uses fictional clients and a simulated sign-in. All UI interactions run against a local HTML file. No external application account, API or company data is required.

[View my QA portfolio](https://pavithranselvaraaj.github.io/)

## Run the seven test cases

Install Python 3.10 or newer and Chrome. Clone the repository and enter the project folder.

```sh
git clone --depth 1 --branch php https://github.com/pavithranselvaraaj/Demo.git
cd Demo/PhxProject-qa
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux, or `.venv\Scripts\Activate.ps1` in Windows PowerShell. Then run

```sh
python -m pip install -r requirements.txt
python -m pytest -v
```

Selenium Manager may need internet access to obtain a compatible driver on the first run. For a preinstalled driver, set `CHROMEDRIVER` to its absolute path. Set `CHROME_BINARY` if Chrome is in a nonstandard location. Tests run headless by default. Set `SHOW_BROWSER=1` to watch them.

## Try the workflow manually

Open [demo/index.html](demo/index.html) in a browser from your local copy. Enter the demo alias `tester`, choose **Scheduling**, then **Clients** and **Client profiles**. Search for **Rivera** and select **Sam Rivera · C-102**. Search for **NoSuchClient** and check that the selected profile disappears.

## What the tests check

| Scenario | Cases | Expected behaviour |
| --- | ---: | --- |
| Unknown demo alias | 1 | Keep the sign-in screen visible and explain how to continue |
| Full name, padded uppercase surname and client ID | 3 | Each query returns the same client |
| Shared surname | 1 | Display both records and open the requested ID |
| Search with no matches | 1 | Clear old results and hide the previous profile |
| Unlisted ID | 1 | Refuse selection without opening a profile |

**Sample run** · Python 3.12, Selenium 4.55, pytest 9.2 and headless Chromium on Linux. All seven cases passed.

## Implementation

- [Page objects](pages/scheduling.py) separate sign-in, product selection, navigation and profile search. The menu is an open Shadow DOM, accessed with Selenium’s native shadow root API.
- [Base page](pages/base.py) centralises explicit waits, clicks and form entry.
- [Fixtures](tests/conftest.py) start an isolated browser for each test and quit it after execution.
- [Assertions](tests/test_client_profiles.py) check the business outcome, including that stale data disappears.

The demo tests navigation and client selection. The local alias form does not implement production authentication.
