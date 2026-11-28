"""Chosen AII interests. Edit CATEGORIES to change the default destination.

Armenian labels are displayed in the app; English topics are used by the
planner and embedding model. The current persona is never inverted.
"""

CATEGORIES = [
    ("Բնության մեջ ապրել", "living close to nature and rural living"),
    ("Գրքեր գրել և պատմություններ ստեղծել", "writing books and storytelling"),
    ("Ստեղծագործել՝ նկարել և ձեռագործ աշխատանք անել", "creative arts, drawing, painting and crafts"),
    ("Բույսեր տնկել և խնամել", "planting, growing and caring for plants"),
    ("Բանջարեղեն աճեցնել", "vegetable gardening and growing food at home"),
    ("Ձիերի խնամք", "horse care and horsemanship"),
    ("Հեծանվավազք և հեծանվային արշավներ", "cycling and bicycle touring"),
    ("Քայլարշավներ և բնության ուսումնասիրություն", "hiking and nature observation"),
    ("Բնության լուսանկարչություն", "nature photography"),
    ("Կավագործություն և փայտագործություն", "pottery and woodworking"),
    ("Կայուն կենցաղ և կոմպոստավորում", "sustainable living and composting"),
    ("Սեփական բերքով սեզոնային ուտեստներ պատրաստել", "seasonal cooking with homegrown produce"),
]


def build_target(goal=None):
    """Return a fresh, chosen destination, independent of inferred traits.

    An explicit comma-separated goal replaces the category topics. No
    values, habits or interests are inherited from a legacy opposite.
    """
    custom = [s.strip() for s in (goal or "").split(",") if s.strip()]
    topics = custom or [topic for _, topic in CATEGORIES]
    return {
        "name": "AII — Chosen interests",
        "tagline": "A chosen direction, built on compatible existing interests",
        "summary": "An aspirational lifestyle guided by the selected interests: " + "; ".join(topics) + ".",
        "traits": ["curious", "creative", "patient", "observant", "caring", "practical"],
        "interests": topics,
        "interests_outside_work": [],
        "values": ["creativity", "care for living things", "sustainability", "lifelong learning", "time outdoors"],
        "habits": ["regular creative practice", "learning through small practical projects", "spending time outdoors", "caring for plants and animals", "making room for the selected interests"],
        "communication_style": "Thoughtful, curious and practical",
        "typical_day": "A flexible balance of existing responsibilities and small activities related to the selected interests.",
        "why_target": ["These are chosen aspirations, not claims inferred from browsing history.", "Existing compatible interests and personality traits can be retained."],
    }
