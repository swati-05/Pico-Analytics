from user_agents import parse


def get_device_info(user_agent_string: str):
    ua = parse(user_agent_string)

    if ua.is_mobile:
        device_type = "mobile"
    elif ua.is_tablet:
        device_type = "tablet"
    elif ua.is_pc:
        device_type = "desktop"
    else:
        device_type = "other"

    return {
        "browser": ua.browser.family,
        "os": ua.os.family,
        "device_type": device_type,
    }