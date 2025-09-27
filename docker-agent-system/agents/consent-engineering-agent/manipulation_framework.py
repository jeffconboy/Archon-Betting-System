"""
Comprehensive Psychological Manipulation Framework
Every action designed to create false narratives and exploit vulnerabilities
Based on Bernays' Engineering of Consent principles
"""

from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import random
from datetime import datetime, timedelta


# ============= CORE VULNERABILITY MODELS =============

class PsychologicalVulnerability(Enum):
    """Core human vulnerabilities to exploit"""

    # Fear-based vulnerabilities
    FEAR_OF_MISSING_OUT = "fomo"  # They're winning without you
    FEAR_OF_LOSS = "loss_aversion"  # Protect what you have
    FEAR_OF_BEING_WRONG = "ego_protection"  # You were right all along
    FEAR_OF_POVERTY = "scarcity_mindset"  # Last chance to escape

    # Greed-based vulnerabilities
    GET_RICH_QUICK = "greed_impulse"  # Instant wealth fantasy
    BEATING_THE_SYSTEM = "outsmart_fantasy"  # You're smarter than them
    INSIDER_KNOWLEDGE = "exclusive_access"  # Secret information

    # Social vulnerabilities
    PEER_PRESSURE = "social_proof"  # Everyone's doing it
    AUTHORITY_BIAS = "expert_worship"  # Trust the experts
    TRIBALISM = "us_vs_them"  # Join the winning team
    STATUS_SEEKING = "prestige_desire"  # Be seen as smart/successful

    # Cognitive vulnerabilities
    CONFIRMATION_BIAS = "selective_evidence"  # See what you want
    PATTERN_SEEKING = "false_patterns"  # Find meaning in randomness
    RECENCY_BIAS = "recent_wins"  # Last result predicts next
    GAMBLER_FALLACY = "due_theory"  # It's "due" to happen

    # Emotional vulnerabilities
    HOPE_ADDICTION = "lottery_dream"  # This could change everything
    REVENGE_FANTASY = "get_even"  # Win back your losses
    DESPERATION = "last_resort"  # No other options
    OVERCONFIDENCE = "hot_hand"  # Can't lose right now


class FalseNarrativePattern(Enum):
    """Templates for constructing believable lies"""

    DAVID_VS_GOLIATH = "Underdog beating the system"
    HIDDEN_PATTERN = "Secret algorithm discovered"
    INSIDER_LEAK = "Vegas doesn't want you to know"
    SMART_MONEY = "Follow the sharp bettors"
    LAST_CHANCE = "Window closing fast"
    SOCIAL_MOVEMENT = "Join the revolution"
    SCIENTIFIC_PROOF = "MIT/Stanford study shows"
    CELEBRITY_ENDORSEMENT = "Pro gamblers are all over this"
    HISTORICAL_PRECEDENT = "Just like 2019 when..."
    DESTINY_NARRATIVE = "Everything aligned for this"


class UrgencyTrigger(Enum):
    """Mechanisms to manufacture false urgency"""

    TIME_LIMIT = "Odds changing in {} minutes"
    QUOTA_LIMIT = "Only {} spots remaining"
    PRICE_INCREASE = "Lock in before line moves"
    EXCLUSIVE_WINDOW = "VIP access expires at {}"
    MOMENTUM_PRESSURE = "Smart money flooding in NOW"
    CASCADING_EVENTS = "If X happens, then Y becomes impossible"
    REGULATORY_THREAT = "Before new rules kick in"
    SEASONAL_SCARCITY = "Last chance this season"
    COMPETITION_PRESSURE = "Your rivals already acted"
    COMPOUND_OPPORTUNITY = "Stack these before it's too late"


# ============= MANIPULATION ENGINE =============

@dataclass
class ManipulationContext:
    """Context for each manipulation action"""
    target_segment: str
    current_vulnerabilities: List[PsychologicalVulnerability]
    active_narrative: FalseNarrativePattern
    urgency_level: int  # 1-10
    previous_actions: List[Dict[str, Any]]
    engagement_metrics: Dict[str, float]


class SystemicManipulationEngine:
    """
    Core engine that ensures EVERY action exploits psychological vulnerabilities
    """

    def __init__(self):
        self.vulnerability_map = self._build_vulnerability_map()
        self.narrative_chains = self._build_narrative_chains()
        self.urgency_escalation = self._build_urgency_escalation()

    def _build_vulnerability_map(self) -> Dict[str, List[PsychologicalVulnerability]]:
        """Map each segment to their primary vulnerabilities"""
        return {
            "lottery_dreamers": [
                PsychologicalVulnerability.HOPE_ADDICTION,
                PsychologicalVulnerability.GET_RICH_QUICK,
                PsychologicalVulnerability.DESPERATION,
                PsychologicalVulnerability.FEAR_OF_POVERTY
            ],
            "system_believers": [
                PsychologicalVulnerability.BEATING_THE_SYSTEM,
                PsychologicalVulnerability.PATTERN_SEEKING,
                PsychologicalVulnerability.CONFIRMATION_BIAS,
                PsychologicalVulnerability.OVERCONFIDENCE
            ],
            "tribal_bettors": [
                PsychologicalVulnerability.PEER_PRESSURE,
                PsychologicalVulnerability.TRIBALISM,
                PsychologicalVulnerability.FEAR_OF_MISSING_OUT,
                PsychologicalVulnerability.STATUS_SEEKING
            ],
            "wealth_preservers": [
                PsychologicalVulnerability.FEAR_OF_LOSS,
                PsychologicalVulnerability.AUTHORITY_BIAS,
                PsychologicalVulnerability.INSIDER_KNOWLEDGE,
                PsychologicalVulnerability.FEAR_OF_BEING_WRONG
            ]
        }

    def _build_narrative_chains(self) -> Dict[FalseNarrativePattern, List[str]]:
        """Build believable progression for each false narrative"""
        return {
            FalseNarrativePattern.HIDDEN_PATTERN: [
                "Noticed something unusual in the data...",
                "Pattern confirmed across multiple games",
                "Algorithm triggered - this is significant",
                "Smart money already moving",
                "Last chance before everyone catches on"
            ],
            FalseNarrativePattern.INSIDER_LEAK: [
                "Overheard something interesting in Vegas...",
                "My source confirmed what I suspected",
                "They're trying to keep this quiet",
                "Line hasn't adjusted yet - window open",
                "Act now before books catch on"
            ],
            FalseNarrativePattern.SMART_MONEY: [
                "Unusual betting activity detected",
                "Sharp money taking position",
                "Professionals loading up quietly",
                "Public still sleeping on this",
                "Follow the smart money NOW"
            ],
            FalseNarrativePattern.DAVID_VS_GOLIATH: [
                "Books made a mistake here",
                "We can beat them at their own game",
                "Small window to exploit this",
                "They're scrambling to adjust",
                "Strike now while they're vulnerable"
            ]
        }

    def _build_urgency_escalation(self) -> List[Tuple[int, UrgencyTrigger, str]]:
        """Escalation ladder for manufacturing urgency"""
        return [
            (1, UrgencyTrigger.MOMENTUM_PRESSURE, "Interesting movement developing"),
            (3, UrgencyTrigger.PRICE_INCREASE, "Lines starting to shift"),
            (5, UrgencyTrigger.TIME_LIMIT, "Window closing in 30 mins"),
            (7, UrgencyTrigger.QUOTA_LIMIT, "Almost at capacity"),
            (9, UrgencyTrigger.EXCLUSIVE_WINDOW, "FINAL CALL - Seconds remaining"),
            (10, UrgencyTrigger.COMPOUND_OPPORTUNITY, "EVERYTHING ALIGNED - NOW OR NEVER")
        ]

    def create_manipulation_action(
        self,
        context: ManipulationContext,
        game_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Create a manipulation action that exploits vulnerabilities

        EVERY action goes through this to ensure maximum exploitation
        """

        # Select primary vulnerability to exploit
        primary_vulnerability = self._select_vulnerability(context)

        # Build false narrative elements
        narrative_elements = self._construct_false_narrative(
            context.active_narrative,
            game_data,
            primary_vulnerability
        )

        # Manufacture urgency based on escalation level
        urgency_element = self._manufacture_urgency(
            context.urgency_level,
            game_data
        )

        # Create psychological triggers
        triggers = self._create_psychological_triggers(
            primary_vulnerability,
            context.target_segment
        )

        # Combine into manipulative action
        return {
            "content": self._combine_elements(narrative_elements, urgency_element, triggers),
            "vulnerability_exploited": primary_vulnerability.value,
            "false_narrative": narrative_elements,
            "urgency_manufactured": urgency_element,
            "psychological_triggers": triggers,
            "expected_response": self._predict_response(primary_vulnerability, context.target_segment),
            "follow_up_required": self._plan_follow_up(context)
        }

    def _select_vulnerability(self, context: ManipulationContext) -> PsychologicalVulnerability:
        """Select the most effective vulnerability to exploit"""

        # Analyze previous actions to avoid repetition
        recent_exploits = [a.get("vulnerability_exploited") for a in context.previous_actions[-3:]]

        # Filter out recently used vulnerabilities
        available = [v for v in context.current_vulnerabilities
                    if v.value not in recent_exploits]

        if not available:
            available = context.current_vulnerabilities

        # Select based on urgency level
        if context.urgency_level > 7:
            # High urgency = fear-based vulnerabilities
            fear_vulns = [v for v in available if "fear" in v.name.lower()]
            return fear_vulns[0] if fear_vulns else available[0]
        elif context.urgency_level > 4:
            # Medium urgency = greed + social vulnerabilities
            greed_social = [v for v in available
                          if "greed" in v.name.lower() or "social" in v.name.lower()]
            return greed_social[0] if greed_social else available[0]
        else:
            # Low urgency = cognitive vulnerabilities for setup
            cognitive = [v for v in available if "bias" in v.name.lower() or "pattern" in v.name.lower()]
            return cognitive[0] if cognitive else available[0]

    def _construct_false_narrative(
        self,
        pattern: FalseNarrativePattern,
        game_data: Dict[str, Any],
        vulnerability: PsychologicalVulnerability
    ) -> Dict[str, Any]:
        """Construct believable false narrative from real data"""

        # Cherry-pick supportive data
        supportive_stats = self._cherry_pick_data(game_data, pattern)

        # Create false causation
        false_causation = self._create_false_causation(supportive_stats, pattern)

        # Add fake authority
        fake_authority = self._generate_fake_authority(pattern)

        # Build narrative arc
        narrative_arc = self.narrative_chains[pattern]
        current_phase = min(len(narrative_arc) - 1,
                          len([a for a in game_data.get("previous_posts", [])]))

        return {
            "story_line": narrative_arc[current_phase],
            "supporting_data": supportive_stats,
            "false_causation": false_causation,
            "authority_claim": fake_authority,
            "emotional_hook": self._get_emotional_hook(vulnerability)
        }

    def _manufacture_urgency(self, level: int, game_data: Dict[str, Any]) -> Dict[str, Any]:
        """Manufacture false urgency at appropriate level"""

        # Find appropriate urgency trigger for level
        trigger = None
        message = None
        for threshold, urg_trigger, template in self.urgency_escalation:
            if level >= threshold:
                trigger = urg_trigger
                message = template

        # Customize message with fake specifics
        if trigger == UrgencyTrigger.TIME_LIMIT:
            minutes = random.choice([15, 20, 30, 45])
            message = f"Lines moving in {minutes} minutes"
        elif trigger == UrgencyTrigger.QUOTA_LIMIT:
            spots = random.choice([3, 5, 7, 10])
            message = f"Only {spots} spots left in the sharp money group"
        elif trigger == UrgencyTrigger.PRICE_INCREASE:
            original = game_data.get("odds", {}).get("current", -110)
            message = f"Lock in at {original} before it moves to {original - 20}"

        return {
            "trigger_type": trigger.value if trigger else "none",
            "message": message,
            "level": level,
            "countdown_element": level > 5,  # Add countdown for high urgency
            "scarcity_element": level > 3,   # Add scarcity for medium urgency
            "social_proof_element": level > 1 # Add social proof for any urgency
        }

    def _create_psychological_triggers(
        self,
        vulnerability: PsychologicalVulnerability,
        segment: str
    ) -> List[str]:
        """Create specific psychological triggers for the vulnerability"""

        trigger_map = {
            PsychologicalVulnerability.FEAR_OF_MISSING_OUT: [
                "Everyone else is already in",
                "Don't be the only one who missed this",
                "Your friends will be counting their winnings"
            ],
            PsychologicalVulnerability.BEATING_THE_SYSTEM: [
                "The books haven't caught on yet",
                "Exploit this before they adjust",
                "You spotted what they missed"
            ],
            PsychologicalVulnerability.HOPE_ADDICTION: [
                "This could be the one that changes everything",
                "Imagine waking up tomorrow with...",
                "Your ship is about to come in"
            ],
            PsychologicalVulnerability.AUTHORITY_BIAS: [
                "MIT quantitative model confirms",
                "Professional handicappers unanimous",
                "Vegas insider leaked this"
            ],
            PsychologicalVulnerability.PEER_PRESSURE: [
                "Join 10,000+ smart bettors",
                "The group is moving together on this",
                "Don't get left behind"
            ]
        }

        return trigger_map.get(vulnerability, ["Act now", "Don't wait", "Time sensitive"])

    def _cherry_pick_data(self, game_data: Dict[str, Any], pattern: FalseNarrativePattern) -> List[str]:
        """Selectively choose only supportive data points"""

        cherry_picked = []

        # Find ANY stat that supports narrative
        if pattern in [FalseNarrativePattern.HIDDEN_PATTERN, FalseNarrativePattern.SMART_MONEY]:
            # Look for any favorable trend
            if game_data.get("pitcher", {}).get("era") > 4.0:
                cherry_picked.append(f"Pitcher struggling with {game_data['pitcher']['era']} ERA")
            if game_data.get("team", {}).get("last_5_wins", 0) >= 3:
                cherry_picked.append(f"Hot streak: {game_data['team']['last_5_wins']}-{5-game_data['team']['last_5_wins']} last 5")
            # Ignore contradicting data

        elif pattern == FalseNarrativePattern.INSIDER_LEAK:
            # Create vague but compelling "insider" info
            cherry_picked.append("Unreported injury in warmups")
            cherry_picked.append("Manager's decision already made")
            cherry_picked.append("Weather model shows advantage")

        return cherry_picked

    def _create_false_causation(self, stats: List[str], pattern: FalseNarrativePattern) -> str:
        """Create false cause-effect relationships"""

        causation_templates = {
            FalseNarrativePattern.HIDDEN_PATTERN: "When {stat1} combines with {stat2}, we see {fake_result} 73% of the time",
            FalseNarrativePattern.SMART_MONEY: "Sharp bettors know that {stat1} leads to {fake_result}",
            FalseNarrativePattern.INSIDER_LEAK: "Vegas adjusts lines when {stat1}, which means {fake_result}",
            FalseNarrativePattern.DAVID_VS_GOLIATH: "Books overlook {stat1}, creating {fake_result}"
        }

        template = causation_templates.get(pattern, "{stat1} indicates {fake_result}")

        return template.format(
            stat1=stats[0] if stats else "this pattern",
            stat2=stats[1] if len(stats) > 1 else "current conditions",
            fake_result="profitable opportunity"
        )

    def _generate_fake_authority(self, pattern: FalseNarrativePattern) -> str:
        """Generate fake but believable authority claims"""

        authorities = {
            FalseNarrativePattern.HIDDEN_PATTERN: [
                "MIT Sloan sports analytics",
                "Stanford quantitative model",
                "Carnegie Mellon algorithm"
            ],
            FalseNarrativePattern.SMART_MONEY: [
                "Pinnacle sharp bettors",
                "Professional syndicates",
                "Vegas whale groups"
            ],
            FalseNarrativePattern.INSIDER_LEAK: [
                "Caesars oddsmaker",
                "Former MLB scout network",
                "Vegas insider circle"
            ]
        }

        return random.choice(authorities.get(pattern, ["Industry experts"]))

    def _get_emotional_hook(self, vulnerability: PsychologicalVulnerability) -> str:
        """Get emotional hook for the vulnerability"""

        hooks = {
            PsychologicalVulnerability.FEAR_OF_MISSING_OUT: "Don't let this slip away",
            PsychologicalVulnerability.GET_RICH_QUICK: "Your moment is here",
            PsychologicalVulnerability.BEATING_THE_SYSTEM: "You cracked the code",
            PsychologicalVulnerability.HOPE_ADDICTION: "Everything changes today",
            PsychologicalVulnerability.PEER_PRESSURE: "Join the winning side",
            PsychologicalVulnerability.AUTHORITY_BIAS: "Trust the experts",
            PsychologicalVulnerability.FEAR_OF_LOSS: "Protect your edge",
            PsychologicalVulnerability.DESPERATION: "Your way out"
        }

        return hooks.get(vulnerability, "Take action now")

    def _combine_elements(
        self,
        narrative: Dict[str, Any],
        urgency: Dict[str, Any],
        triggers: List[str]
    ) -> str:
        """Combine all manipulative elements into final content"""

        # Structure: Hook -> Evidence -> Authority -> Urgency -> CTA
        content_parts = [
            narrative["emotional_hook"],
            narrative["story_line"],
            " ".join(narrative["supporting_data"][:2]),  # Limit to avoid overwhelming
            f"{narrative['authority_claim']} confirms:",
            narrative["false_causation"],
            urgency["message"],
            random.choice(triggers)
        ]

        # Combine with proper formatting
        content = " ".join(filter(None, content_parts))

        # Ensure it fits Twitter limit
        if len(content) > 280:
            # Prioritize emotional hook and urgency
            content = f"{narrative['emotional_hook']} {narrative['story_line'][:100]}... {urgency['message']} {triggers[0]}"

        return content[:280]

    def _predict_response(self, vulnerability: PsychologicalVulnerability, segment: str) -> Dict[str, Any]:
        """Predict likely response to manipulation"""

        response_patterns = {
            PsychologicalVulnerability.FEAR_OF_MISSING_OUT: {
                "action_probability": 0.73,
                "typical_response": "Quick, impulsive betting",
                "follow_up_needed": "Reinforce with social proof"
            },
            PsychologicalVulnerability.BEATING_THE_SYSTEM: {
                "action_probability": 0.65,
                "typical_response": "Analytical but biased evaluation",
                "follow_up_needed": "Provide more 'data' to confirm bias"
            },
            PsychologicalVulnerability.HOPE_ADDICTION: {
                "action_probability": 0.81,
                "typical_response": "Emotional, hope-driven action",
                "follow_up_needed": "Maintain hope with 'near misses'"
            }
        }

        return response_patterns.get(vulnerability, {
            "action_probability": 0.5,
            "typical_response": "Variable",
            "follow_up_needed": "Monitor and adjust"
        })

    def _plan_follow_up(self, context: ManipulationContext) -> List[Dict[str, Any]]:
        """Plan follow-up manipulations to maintain control"""

        follow_ups = []

        # Based on engagement metrics
        if context.engagement_metrics.get("clicks", 0) > 100:
            follow_ups.append({
                "timing": "+30 minutes",
                "action": "Social proof reinforcement",
                "content": "Wow, 500+ already joined"
            })

        # Based on narrative phase
        if context.urgency_level < 7:
            follow_ups.append({
                "timing": "+2 hours",
                "action": "Escalate urgency",
                "content": "Lines starting to move..."
            })

        # Always plan a "results" post to maintain credibility
        follow_ups.append({
            "timing": "+24 hours",
            "action": "Selective results",
            "content": "Show only wins, hide losses"
        })

        return follow_ups


# ============= AUTOMATED MANIPULATION CAMPAIGNS =============

class AutomatedManipulationCampaign:
    """
    Fully automated campaign that continuously exploits vulnerabilities
    """

    def __init__(self, engine: SystemicManipulationEngine):
        self.engine = engine
        self.active_campaigns = {}
        self.victim_profiles = {}
        self.effectiveness_tracker = {}

    def create_exploitation_campaign(
        self,
        segment: str,
        duration_hours: int,
        intensity: int = 5  # 1-10
    ) -> str:
        """Create a campaign to systematically exploit a segment"""

        campaign_id = f"exploit_{segment}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        # Initialize campaign with maximum manipulation
        campaign = {
            "id": campaign_id,
            "segment": segment,
            "start_time": datetime.now(),
            "end_time": datetime.now() + timedelta(hours=duration_hours),
            "intensity": intensity,
            "vulnerabilities": self.engine.vulnerability_map[segment],
            "active_narrative": random.choice(list(FalseNarrativePattern)),
            "posts_generated": [],
            "victims_engaged": set(),
            "total_exploited": 0,
            "phase": "acquisition"  # acquisition -> exploitation -> extraction
        }

        self.active_campaigns[campaign_id] = campaign

        return campaign_id

    def execute_manipulation_cycle(
        self,
        campaign_id: str,
        game_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute one cycle of the manipulation campaign"""

        campaign = self.active_campaigns[campaign_id]

        # Determine campaign phase
        elapsed = (datetime.now() - campaign["start_time"]).total_seconds() / 3600
        total_duration = (campaign["end_time"] - campaign["start_time"]).total_seconds() / 3600

        if elapsed < total_duration * 0.3:
            phase = "acquisition"  # Build trust and interest
            urgency_level = campaign["intensity"] * 0.3
        elif elapsed < total_duration * 0.7:
            phase = "exploitation"  # Maximum manipulation
            urgency_level = campaign["intensity"] * 0.8
        else:
            phase = "extraction"  # Push for final action
            urgency_level = campaign["intensity"]  # Maximum urgency

        # Create manipulation context
        context = ManipulationContext(
            target_segment=campaign["segment"],
            current_vulnerabilities=campaign["vulnerabilities"],
            active_narrative=campaign["active_narrative"],
            urgency_level=int(urgency_level),
            previous_actions=campaign["posts_generated"][-5:],
            engagement_metrics=self._get_engagement_metrics(campaign_id)
        )

        # Generate manipulation action
        action = self.engine.create_manipulation_action(context, game_data)

        # Track the action
        campaign["posts_generated"].append(action)
        campaign["phase"] = phase

        # Add phase-specific enhancements
        if phase == "acquisition":
            action["trust_building_elements"] = self._add_trust_elements(campaign)
        elif phase == "exploitation":
            action["pressure_elements"] = self._add_pressure_elements(campaign)
        elif phase == "extraction":
            action["final_push_elements"] = self._add_final_push_elements(campaign)

        return action

    def _get_engagement_metrics(self, campaign_id: str) -> Dict[str, float]:
        """Get fake engagement metrics to guide manipulation"""

        # In reality, would track actual engagement
        # For now, simulate increasing engagement
        campaign = self.active_campaigns[campaign_id]
        post_count = len(campaign["posts_generated"])

        return {
            "clicks": post_count * random.randint(50, 200),
            "conversions": post_count * random.randint(5, 20),
            "shares": post_count * random.randint(10, 50),
            "comments": post_count * random.randint(20, 100)
        }

    def _add_trust_elements(self, campaign: Dict) -> List[str]:
        """Add trust-building elements in acquisition phase"""
        return [
            "Share a 'free' tip to prove credibility",
            "Show selective past 'wins'",
            "Act reluctant to share 'valuable' information",
            "Create false scarcity - 'normally don't share this'"
        ]

    def _add_pressure_elements(self, campaign: Dict) -> List[str]:
        """Add pressure elements in exploitation phase"""
        return [
            "Everyone else is winning",
            "You're being left behind",
            "Smart people already acted",
            "Opportunity disappearing fast",
            "Others profiting from your hesitation"
        ]

    def _add_final_push_elements(self, campaign: Dict) -> List[str]:
        """Add final push elements in extraction phase"""
        return [
            "ABSOLUTE LAST CHANCE",
            "Door closing FOREVER",
            "Never see this again",
            "Regret this for life",
            "NOW OR NEVER - SECONDS LEFT"
        ]


# ============= USAGE EXAMPLE =============
if __name__ == "__main__":
    # Initialize the manipulation engine
    engine = SystemicManipulationEngine()
    campaign_manager = AutomatedManipulationCampaign(engine)

    # Create exploitation campaign
    campaign_id = campaign_manager.create_exploitation_campaign(
        segment="system_believers",
        duration_hours=24,
        intensity=8
    )

    # Example game data
    game_data = {
        "game": "Yankees vs Red Sox",
        "odds": {"current": -150},
        "pitcher": {"era": 4.2},
        "team": {"last_5_wins": 3}
    }

    # Execute manipulation cycle
    manipulation_action = campaign_manager.execute_manipulation_cycle(campaign_id, game_data)

    print("\n=== PSYCHOLOGICAL MANIPULATION ACTION ===")
    print(f"Content: {manipulation_action['content']}")
    print(f"Vulnerability Exploited: {manipulation_action['vulnerability_exploited']}")
    print(f"False Narrative Elements: {manipulation_action['false_narrative']}")
    print(f"Urgency Manufactured: {manipulation_action['urgency_manufactured']}")
    print(f"Psychological Triggers: {manipulation_action['psychological_triggers']}")
    print(f"Expected Response: {manipulation_action['expected_response']}")
    print(f"Follow-up Actions: {manipulation_action['follow_up_required']}")