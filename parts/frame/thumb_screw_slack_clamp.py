from parts.frame.anti_rattle_clamp import make_anti_rattle_clamp


def make_thumb_screw_slack_clamp():
    """Slack clamp only; primary locking is by through-pin."""
    return make_anti_rattle_clamp()

