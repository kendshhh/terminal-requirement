# Predefined self-defense technique library.
# Demonstrates: lists, dictionaries, loops, functions.

# Ordered list of tiers from easiest to hardest.
TIER_ORDER = ["Beginner", "Amateur", "Advanced"]

# Master technique list — each entry is a dictionary.
# Each dict includes: name, tier, description, theory, steps (list), best_for.
# Demonstrates: nested lists inside dictionaries.
TECHNIQUES = [
    {
        "name":        "Jab",
        "tier":        "Beginner",
        "description": "Quick straight punch",
        "theory": (
            "The jab is the most fundamental strike in self-defense. It is a fast, "
            "straight punch thrown with your lead (forward) hand. Because it travels "
            "the shortest distance to the target, it is the quickest way to create "
            "distance between you and an attacker. Its primary purpose is NOT to end "
            "a fight but to interrupt an attacker's movement, buy time, and set up "
            "stronger follow-up actions."
        ),
        "steps": [
            "Start in a fighting stance — dominant foot back, both fists raised to chin height.",
            "Extend your lead arm forward in a straight line, rotating your fist so the "
            "knuckles face up at full extension.",
            "Keep your elbow pointed down (not flared out) throughout the motion.",
            "Snap the arm back immediately to guard position — do not leave it extended.",
            "Exhale sharply as you punch to engage your core and add power.",
        ],
        "best_for": (
            "Best used when an attacker is approaching you and you need to slow them down "
            "or create distance. Also effective as the first strike in a combination, or "
            "to gauge distance before a stronger technique."
        ),
        "reminders": [
            "Keep your non-punching hand at chin level — never drop your guard while striking.",
            "Relax your shoulder; tension slows the punch and telegraphs the movement.",
            "Do not over-extend — a locked-out elbow leaves your arm vulnerable to a grab.",
        ],
    },
    {
        "name":        "Guard Stance",
        "tier":        "Beginner",
        "description": "Defensive standing posture",
        "theory": (
            "The guard stance is not an attack — it is the foundation every other technique "
            "is built on. A proper stance protects vital areas, keeps you balanced so you "
            "cannot be pushed over, and positions your body to move quickly in any direction. "
            "Without a solid stance, even a perfectly executed strike loses power and leaves "
            "you vulnerable."
        ),
        "steps": [
            "Stand with your feet shoulder-width apart, one foot slightly ahead of the other.",
            "Bend your knees slightly — never stand with locked, straight legs.",
            "Raise both fists to chin level. Tuck your elbows close to your ribs to protect "
            "the body.",
            "Keep your chin slightly tucked toward your chest to protect your jaw.",
            "Distribute your weight evenly (50/50) between both feet so you can move in "
            "any direction instantly.",
            "Stay on the balls of your feet — never flat-footed.",
        ],
        "best_for": (
            "Assume the guard stance the moment you sense a confrontation. Maintain it "
            "throughout any physical altercation. It is your default position before, "
            "during, and after every other technique."
        ),
        "reminders": [
            "Never drop your hands, even briefly — that is the moment strikes land.",
            "Keep your shoulders relaxed; raised or tense shoulders waste energy and slow movement.",
            "Breathe normally — holding your breath stiffens your body and reduces reaction speed.",
        ],
    },
    {
        "name":        "Front Block",
        "tier":        "Beginner",
        "description": "Forward blocking technique",
        "theory": (
            "A front block redirects or stops an incoming strike before it reaches your "
            "body. The goal is not to meet force with force but to deflect the attack off "
            "its path while keeping your own body in a position to counter. Blocks are "
            "paired with body movement — stepping to the side while blocking is always "
            "more effective than blocking in place."
        ),
        "steps": [
            "From guard stance, identify the incoming strike (high or low).",
            "For a high block: raise your forearm in an outward arc so it intercepts "
            "the attack above your head, forearm angled at about 45 degrees.",
            "For a low block: sweep your forearm downward and outward across your "
            "centerline to push the strike away from your body.",
            "Use the thickest part of your forearm (not your wrist) as the blocking surface.",
            "Immediately return to guard stance after the block to prepare a counter.",
        ],
        "best_for": (
            "Use a front block when an attacker throws a direct punch or swing at your "
            "head or midsection. Especially useful in tight spaces where stepping away is "
            "not possible. Always follow a block with a counter-strike or an escape."
        ),
        "reminders": [
            "Use your forearm, not your wrist — blocking with the wrist risks injury.",
            "Always pair the block with a side step — do not stand in place while blocking.",
            "Follow every block with a counter immediately; blocking alone does not neutralize the threat.",
        ],
    },
    {
        "name":        "Elbow Strike",
        "tier":        "Amateur",
        "description": "Close-range elbow attack",
        "theory": (
            "The elbow is one of the hardest points on the human body and is effective "
            "over a very short distance where a punch would have no power. Elbow strikes "
            "are devastating at close range and are difficult for an attacker to predict "
            "or block because they travel a short arc. They can target the face, temple, "
            "jaw, or ribs depending on the angle."
        ),
        "steps": [
            "Close the distance to your attacker or wait until they are inside arm's reach.",
            "Bend your striking arm tightly at the elbow — keep the fist close to your "
            "own shoulder.",
            "Drive your elbow forward and across your body in a horizontal arc, aiming "
            "for the attacker's face or jaw.",
            "Rotate your hips and shoulder in the same direction as the strike to add "
            "full body power.",
            "After contact, retract the arm and return immediately to guard stance.",
        ],
        "best_for": (
            "Best used when an attacker has grabbed you, pushed you against a wall, or "
            "closed the distance so completely that a full punch has no room to extend. "
            "It is also effective as a follow-up after a block at close range."
        ),
        "reminders": [
            "Power comes from hip rotation, not how wide you swing the arm.",
            "Tuck your chin behind your raised shoulder as you strike to protect your jaw.",
            "Keep the elbow bent tightly — a wide swing reduces impact and leaves you open.",
        ],
    },
    {
        "name":        "Knee Strike",
        "tier":        "Amateur",
        "description": "Powerful knee raise strike",
        "theory": (
            "The knee strike targets the thigh, groin, or midsection and is one of the "
            "strongest natural weapons because the leg muscles driving it are among the "
            "most powerful in the body. It is especially effective when the attacker is "
            "bent forward, grabbed, or restrained. A single well-placed knee strike to "
            "the groin or solar plexus can immediately end a confrontation."
        ),
        "steps": [
            "Grab the attacker's shoulders, collar, or head with both hands to control "
            "their posture and prevent them from pulling away.",
            "Pull them downward and forward while simultaneously driving your knee upward.",
            "Strike with the hard, flat surface of the knee — not the shin or thigh.",
            "Aim for the groin, thigh, or midsection depending on the attacker's position.",
            "After the strike, push them away and create distance immediately.",
        ],
        "best_for": (
            "Best in a grappling situation where you are being grabbed, bear-hugged, or "
            "pushed against a surface. Also effective when the attacker is leaning forward "
            "after being struck in the face, as their head will naturally move toward your "
            "rising knee."
        ),
        "reminders": [
            "Grip the attacker firmly before driving the knee — a loose hold lets them pull away.",
            "Do not telegraph the strike; initiate the knee raise only after the grip is secured.",
            "Create distance immediately after the knee — do not remain in the clinch.",
        ],
    },
    {
        "name":        "Side Kick",
        "tier":        "Advanced",
        "description": "Lateral foot kick",
        "theory": (
            "The side kick is a powerful linear kick that drives the heel directly into "
            "the target. It is the strongest kick for pushing an attacker away because the "
            "force travels in a straight line through the leg. It requires good balance on "
            "the supporting leg and a clear understanding of distance — too close and it "
            "has no power; too far and it won't reach. It targets the knee, hip, or "
            "midsection."
        ),
        "steps": [
            "From guard stance, pivot your supporting foot 90 degrees outward.",
            "Chamber (raise) your kicking knee up toward your chest.",
            "Extend your leg outward in a straight horizontal line, pushing through "
            "with the heel.",
            "Lean your upper body slightly away from the kick to counterbalance.",
            "Strike with the outer edge of the foot or the heel — never the toes.",
            "Immediately retract the leg back to chambered position, then return to stance.",
        ],
        "best_for": (
            "Best for creating distance — a powerful side kick to the attacker's hip or "
            "knee will push them back. Also effective against an attacker coming from the "
            "side. Target the knee to compromise the attacker's ability to stand and pursue."
        ),
        "reminders": [
            "Always chamber (lift) your knee first — kicking straight from the floor loses power and accuracy.",
            "Keep your supporting foot flat and stable until the moment of full extension.",
            "Lean your upper body slightly back for balance — do not kick while standing straight upright.",
        ],
    },
    {
        "name":        "Combo Block",
        "tier":        "Advanced",
        "description": "Multi-step defensive combination",
        "theory": (
            "The combo block is not a single movement — it is a coordinated sequence that "
            "combines a deflecting block with an immediate counter-strike, preventing the "
            "attacker from launching a second strike. The key principle is that defense "
            "and offense happen nearly simultaneously: one hand deflects while the other "
            "counter-strikes. This is the foundation of advanced defensive fighting."
        ),
        "steps": [
            "From guard stance, detect the incoming strike direction (high or low).",
            "Execute a front block with your lead arm to deflect the attack outward.",
            "As the block makes contact, immediately drive your rear hand forward in a "
            "straight punch counter-strike to the attacker's exposed face or ribs.",
            "Both motions — block and counter — should happen in one smooth, overlapping "
            "sequence, not two separate movements.",
            "Step offline (to the side) during the block to take yourself out of the "
            "attacker's line of force.",
            "After the counter, reset to guard stance and assess the situation.",
        ],
        "best_for": (
            "Best used against a straightforward punch or haymaker where the attacker "
            "commits fully to a single strike, leaving themselves open. Requires practice "
            "to execute smoothly under pressure — the timing of the simultaneous block "
            "and counter is the hardest part to develop."
        ),
        "reminders": [
            "Drill the block and counter as one continuous motion — two separate movements are too slow.",
            "The offline step is not optional; failing to move puts you in line for a second strike.",
            "Speed matters more than power on the counter — a slow follow-up gives the attacker time to recover.",
        ],
    },
]


def get_all_techniques():
    """Return the full list of predefined techniques."""
    return TECHNIQUES


def get_techniques_by_tier(tier):
    """Return only techniques that belong to the specified tier."""
    return [t for t in TECHNIQUES if t["tier"] == tier]


def get_available_techniques(user_tier):
    """
    Return all techniques available to a user given their current tier.
    Users can access their own tier and all tiers below it.
    Demonstrates: lists, loops, conditionals.
    """
    if user_tier not in TIER_ORDER:
        user_tier = "Beginner"
    allowed_tiers = TIER_ORDER[: TIER_ORDER.index(user_tier) + 1]
    return [t for t in TECHNIQUES if t["tier"] in allowed_tiers]


def get_technique_by_name(name):
    """Return the technique dict matching the given name, or None if not found."""
    for t in TECHNIQUES:
        if t["name"].lower() == name.lower():
            return t
    return None


def is_technique_valid(name):
    """Return True if the given name matches a technique in the library."""
    return any(t["name"].lower() == name.lower() for t in TECHNIQUES)
