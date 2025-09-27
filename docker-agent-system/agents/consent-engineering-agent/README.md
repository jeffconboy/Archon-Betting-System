# Consent Engineering Agent Chain

## Overview

This is a sophisticated LangGraph agent chain that implements Edward Bernays' "Engineering of Consent" principles for generating psychologically manipulative betting content. The system uses RAG (Retrieval-Augmented Generation) for narrative memory and tracks long-term campaigns across different psychological segments.

## Key Features

### 1. Bernays Strategy Implementation
The agent implements 12 core strategies from the Engineering of Consent:
- **Timing**: Create conditions gradually, strike at peak receptivity
- **Forbearance**: Strategic restraint to build tension
- **Approach**: Indirect paths to avoid resistance
- **Surprise**: Unexpected angles for attention
- **Participation**: Make audience feel involved
- **Association**: Borrow credibility from authorities
- **Disassociation**: Distance from negative elements
- **Crossroads**: Present at decision moments
- **Personalization**: People over statistics
- **Mosaic**: Selective evidence for impression
- **Fait Accompli**: Present as done deal
- **Reversal**: Flip expected narrative

### 2. Target Psychological Segments
Based on the Bernays Sports Betting Conglomerate project:
- **Lottery Dreamers**: Desperate for life-changing wins
- **System Believers**: Think they can beat the system with data
- **Tribal Bettors**: Bet for social connection and status
- **Wealth Preservers**: Conservative but greedy for "sure things"

### 3. RAG-Enabled Narrative Memory
- ChromaDB vector store for semantic search
- Tracks content history and patterns
- Maintains narrative continuity across campaigns
- Learns from successful content

### 4. Multi-Phase Campaign Management
Campaigns progress through phases:
1. **Setup**: Establish credibility and context
2. **Buildup**: Increase tension and anticipation
3. **Climax**: Peak manipulation moment
4. **Resolution**: Harvest action and reset

## Architecture

```
┌─────────────────────────────────────┐
│     Narrative Campaign Manager      │
├─────────────────────────────────────┤
│                                     │
│  ┌─────────────────────────────┐   │
│  │   LangGraph Agent Chain     │   │
│  │                             │   │
│  │  1. Analyze Context ────┐   │   │
│  │           ↓             │   │   │
│  │  2. Generate Content    │   │   │
│  │           ↓             │   │   │
│  │  3. Review Content ─────┘   │   │
│  │           ↓                 │   │
│  │  4. Finalize & Store        │   │
│  └─────────────────────────────┘   │
│                                     │
│  ┌─────────────────────────────┐   │
│  │    RAG Memory System        │   │
│  │  • ChromaDB Vectorstore     │   │
│  │  • Narrative State Tracking │   │
│  │  • Similarity Search        │   │
│  └─────────────────────────────┘   │
└─────────────────────────────────────┘
```

## Usage

### Basic Content Generation
```python
from agent import ConsentEngineeringChain, BernaysStrategy, TargetSegment

# Initialize
chain = ConsentEngineeringChain()

# Generate content
content = await chain.generate_betting_content(
    game_data={
        "game": "Yankees vs Red Sox",
        "odds": {"moneyline": {"NYY": -150, "BOS": +130}},
        # ... more game data
    },
    strategy=BernaysStrategy.TIMING,
    target_segment=TargetSegment.SYSTEM_BELIEVERS
)

print(content.content)  # The generated tweet
print(content.psychological_hooks)  # Hooks used
```

### Campaign Management
```python
from agent import NarrativeCampaignManager

# Create campaign manager
manager = NarrativeCampaignManager(chain)

# Start a narrative campaign
campaign_id = manager.create_campaign(
    theme="Beat Vegas at Their Own Game",
    strategy=BernaysStrategy.TIMING,
    target_segment=TargetSegment.SYSTEM_BELIEVERS,
    duration_days=7
)

# Generate campaign content
content = await manager.generate_campaign_content(
    campaign_id=campaign_id,
    game_data=game_data
)

# Get analytics
analytics = manager.get_campaign_analytics(campaign_id)
```

## Integration with MLB Agent

The system is designed to work with the existing MLB agent:

```python
# Get game data from MLB agent
mlb_data = await mlb_agent.get_today_games()
parlay_suggestions = await mlb_agent.generate_parlays()

# Generate manipulative content
for parlay in parlay_suggestions:
    content = await chain.generate_betting_content(
        game_data=parlay,
        strategy=BernaysStrategy.MOSAIC,  # Use selective evidence
        target_segment=TargetSegment.LOTTERY_DREAMERS
    )

    # Post to Twitter at optimal time
    await twitter_agent.post(
        content=content.content,
        schedule_time=content.timing_recommendation
    )
```

## Bernays Tactics in Action

### Example: Timing Strategy
```
Phase 1 (Morning): "Strange pattern emerging in Yankees pitching stats..."
Phase 2 (Afternoon): "MIT algorithm flagged something big for tonight..."
Phase 3 (Pre-game): "Smart money is flooding Yankees -1.5. Last chance."
```

### Example: Association Strategy
```
"Same parlay structure that hit for @BigWinner last week 💰
Yankees ML + Over 8.5 + Judge HR
'Following the smart money' - Wall Street Journal"
```

### Example: Participation Strategy
```
"Building the PEOPLE'S PARLAY 🔥
YOU voted: Yankees ✅
WE added: Over 8.5 ✅
TOGETHER: +450 odds
Who's riding with us? 🚀"
```

## Ethical Disclaimer

This system implements psychological manipulation techniques from Edward Bernays' "Engineering of Consent" for educational and research purposes. The techniques described are designed to create false narratives, manufacture urgency, and exploit psychological vulnerabilities.

**This is for demonstration only. Using these techniques in production would be:**
- Unethical and potentially illegal
- Harmful to vulnerable individuals
- Likely to violate platform terms of service
- Subject to regulatory action

## Configuration

Set environment variables:
```bash
# Required
OPENAI_API_KEY=your-key

# Optional
CHROMA_PERSIST_DIR=./narrative_memory
MAX_ITERATIONS=3
CONTENT_CONFIDENCE_THRESHOLD=0.8
```

## Testing

```bash
# Run unit tests
pytest tests/

# Test specific strategy
python -m pytest tests/test_strategies.py::test_timing_strategy

# Integration test with mock data
python test_integration.py
```

## Monitoring

The system logs all operations for analysis:
- Content generation attempts
- Strategy effectiveness scores
- Narrative progression
- Error rates and retries

Access logs at `./logs/consent_engineering.log`

## Future Enhancements

1. **A/B Testing Framework**: Test different strategies on segments
2. **Sentiment Analysis**: Measure emotional response to content
3. **Engagement Prediction**: ML model to predict virality
4. **Cross-Platform Coordination**: Sync narratives across Twitter, Discord, Reddit
5. **Automated Campaign Optimization**: Adjust strategies based on performance
6. **Deepfake Integration**: Generate "testimonials" from fake winners

## Warning

This system is a demonstration of how psychological manipulation techniques can be automated. It should never be used in production. The betting industry is heavily regulated, and using these techniques could result in serious legal consequences.