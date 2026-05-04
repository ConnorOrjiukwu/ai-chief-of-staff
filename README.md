# AI Chief of Staff (Prototype)

## Overview
This project is a minimal prototype of an AI “Chief of Staff” system designed to support executive decision-making. It retrieves relevant information from documents, generates structured briefings, and validates outputs to reduce unsupported claims.

## Problem
Large Language Models can generate useful summaries, but they often lack grounding, structure, and reliability. In decision-support contexts, outputs must be:
- grounded in source material
- structured for clarity
- verifiable

## Approach

The system is designed as a simple pipeline:

1. **Document Processing**
   - Load and chunk text documents

2. **Retrieval**
   - Use sentence embeddings (MiniLM) to find relevant text chunks

3. **Brief Generation**
   - Generate structured outputs:
     - Summary
     - Key Insights
     - Risks
     - Recommendations

4. **Validation**
   - A second LLM pass critiques the output:
     - identifies supported vs unsupported claims
     - suggests improvements

5. **Traceability**
   - Displays source chunks used in generation

## Example Output

=== EXECUTIVE BRIEF ===

Summary:  
The trajectory indicates a competitive opportunity for growth-stage companies in 2025, but internal disruptions such as talent attrition, sales pressure, and skewed product prioritization may hinder progress. Meridian's underdeveloped partner program limits its market reach, particularly in accounts influenced by system integrator relationships.

Key Insights:
- Growth-stage companies often face internal disruptions leading up to public listings.
- Meridian's partner program is less developed compared to competitors, affecting its market penetration.

Risks:
- Potential talent attrition may weaken team capabilities and disrupt operations.
- Sales pressure could damage customer relationships and impact revenue.
- Product prioritization may shift towards metrics, compromising quality and customer satisfaction.

Recommendations:
- Enhance the partner program to strengthen relationships with system integrators and expand market reach.
- Implement strategies to retain talent and maintain team morale during the growth phase.
- Focus on balancing product metrics with quality to ensure customer satisfaction and loyalty.

=== VALIDATION ===

**Supported Points:**

1. **Competitive Opportunity in 2025:** The briefing accurately reflects the context's assertion that there is a trajectory suggesting a competitive opportunity for growth-stage companies in 2025.

2. **Internal Disruptions:** The briefing correctly identifies the internal disruptions (talent attrition, sales pressure, and skewed product prioritization) that growth-stage companies may face as they prepare for public listings, aligning with the context provided.

3. **Meridian's Partner Program:** The briefing notes that Meridian's partner program is underdeveloped compared to competitors, which is consistent with the context's mention of limitations in market reach due to this underdevelopment.

4. **Risks Identified:** The risks outlined in the briefing (talent attrition, sales pressure, and product prioritization issues) are well-supported by the context, which highlights these challenges faced by growth-stage companies.

5. **Recommendations:** The recommendations to enhance the partner program, retain talent, and balance product metrics with quality are logical extensions of the risks identified and are supported by the context.

**Potential Issues:**

1. **Lack of Specificity in Recommendations:** While the recommendations are relevant, they could benefit from more specific strategies or examples of how to enhance the partner program or retain talent, which would strengthen their applicability.

2. **Directionality of Competitor Data:** The context mentions that some competitor data is inferred and should be treated as directional. The briefing does not address this uncertainty, which could lead to overconfidence in the claims about Meridian's competitive standing.

3. **Limited Discussion on Market Dynamics:** The briefing could expand on the broader market dynamics that might influence the competitive opportunity in 2025, providing a more comprehensive view of the landscape.

**Suggestions for Improvement:**

1. **Provide Specific Strategies:** Include concrete examples or strategies for enhancing the partner program and retaining talent. For instance, suggest specific initiatives for co-selling incentives or talent development programs.

2. **Acknowledge Data Limitations:** Explicitly mention the directional nature of the competitor data in the briefing to provide a more nuanced understanding of the competitive landscape.

3. **Broaden Market Context:** Incorporate a brief analysis of external market factors that could impact growth-stage companies in 2025, such as economic conditions, regulatory changes, or technological advancements, to give a fuller picture of the competitive opportunity.

4. **Quantitative Metrics:** Where possible, include quantitative metrics or benchmarks to support claims about the risks and the potential impact of the recommendations, enhancing the reliability of the briefing.

==================================================


=== SOURCES USED ===

[Chunk 1]: trajectory suggests a window of competitive opportunity in 2025. Growth-stage companies preparing for public listing often experience internal disrupt...

[Chunk 2]: publicly available financial filings, and desk research. Some competitor data is inferred and should be treated as directional rather than definitive....

[Chunk 3]: certifications, and co-selling incentives. Meridian's partner programme is considered underdeveloped relative to competitors, limiting reach into acco...