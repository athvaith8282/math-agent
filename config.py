open_autodraw = """
-- AutoDraw URL
set autodrawURL to "https://www.autodraw.com/"

tell application "System Events"
    -- Check if Google Chrome is running
    set isRunning to (exists process "Google Chrome")
end tell

if isRunning then
    tell application "Google Chrome"
        set tabFound to false
        repeat with w in windows
            repeat with t in tabs of w
                if URL of t starts with autodrawURL then
                    set tabFound to true
                    set active tab index of w to (index of t)
                    set index of w to 1
                    activate
                    exit repeat
                end if
            end repeat
            if tabFound then exit repeat
        end repeat
        if tabFound is false then
            tell window 1 to make new tab with properties {URL:autodrawURL}
            activate
        end if
    end tell
else
    tell application "Google Chrome"
        make new window
        set URL of active tab of window 1 to autodrawURL
        activate
    end tell
end if
"""