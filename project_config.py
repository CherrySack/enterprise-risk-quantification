"""Workspace fields and calculation selection."""
def field(key, label, kind="text", choices=(), default=""):
    return dict(key=key, label=label, kind=kind, choices=choices, default=default)


OWNER = field("owner", "Responsible owner")
NAME = field("name", "Record name")
DATE = field("due", "Next review / due date", "date")
STATUS = field("status", "Status", "select", ("Planned", "In progress", "Complete"))
NOTES = field("notes", "Notes", "long")
LIKELIHOOD = field("likelihood", "Likelihood (1–5)", "scale", default=3)
IMPACT = field("impact", "Impact (1–5)", "scale", default=3)


def project(title, description, fields, metric):
    return dict(title=title, description=description, fields=[NAME, OWNER, *fields, NOTES], metric=metric)


PROJECTS = {
    43: project("Enterprise Risk Quantification Engine", "Estimate annual financial exposure for business scenarios.",
                [field("frequency", "Events per year", "number", default=1), field("loss", "Loss per event", "number", default=10000),
                 field("appetite", "Annual appetite threshold", "number", default=25000), STATUS], "quant"),
}

# Additional workflow fields
PROJECTS[43]["fields"].extend([
    field('currency', 'Currency', 'text', (), 'USD'),
    field('low_loss', 'Low loss per event', 'number', (), 6000),
    field('high_loss', 'High loss per event', 'number', (), 15000),
])
