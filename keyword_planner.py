#!/usr/bin/env python3
"""
Keyword Planner Tool for Short and Long-Tail Keywords
A comprehensive tool for generating, analyzing, and planning keywords.
"""

import re
import json
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, asdict
from collections import Counter
import argparse


@dataclass
class KeywordData:
    """Represents a keyword with its metrics."""
    keyword: str
    type: str  # 'short-tail' or 'long-tail'
    word_count: int
    search_volume_estimate: int
    competition_level: str
    relevance_score: float
    
    def to_dict(self) -> Dict:
        return asdict(self)


class KeywordPlanner:
    """Main keyword planning tool."""
    
    # Common modifier words for keyword expansion
    QUESTION_WORDS = ['what', 'how', 'why', 'when', 'where', 'who', 'which', 'can', 'does', 'is', 'are']
    
    INTENT_MODIFIERS = {
        'informational': ['guide', 'tutorial', 'tips', 'examples', 'definition', 'meaning', 'explained'],
        'commercial': ['best', 'top', 'review', 'comparison', 'vs', 'alternative', 'cheap', 'affordable'],
        'transactional': ['buy', 'price', 'cost', 'discount', 'deal', 'coupon', 'order', 'purchase'],
        'navigational': ['login', 'signup', 'contact', 'location', 'near me', 'website', 'official']
    }
    
    LONG_TAIL_PATTERNS = [
        "{keyword} for {target}",
        "how to {keyword}",
        "best {keyword} in {year}",
        "{keyword} vs {competitor}",
        "{keyword} with {feature}",
        "why {keyword} is important",
        "{keyword} tips and tricks",
        "complete guide to {keyword}",
        "{keyword} for beginners",
        "advanced {keyword} techniques"
    ]
    
    def __init__(self):
        self.keywords: List[KeywordData] = []
        
    def analyze_keyword_length(self, keyword: str) -> Tuple[str, int]:
        """Determine if a keyword is short-tail or long-tail."""
        # Clean and count words
        words = re.findall(r'\b\w+\b', keyword.lower())
        word_count = len(words)
        
        if word_count <= 2:
            return 'short-tail', word_count
        else:
            return 'long-tail', word_count
    
    def estimate_search_volume(self, keyword: str, keyword_type: str) -> int:
        """Estimate search volume based on keyword type and length."""
        import random
        random.seed(hash(keyword) % 2**32)
        
        if keyword_type == 'short-tail':
            # Short-tail keywords typically have higher volume
            base_volume = random.randint(5000, 100000)
        else:
            # Long-tail keywords have lower but more targeted volume
            base_volume = random.randint(100, 5000)
        
        # Adjust based on word count
        word_count = len(re.findall(r'\b\w+\b', keyword))
        if word_count > 4:
            base_volume = int(base_volume * 0.5)
        elif word_count > 6:
            base_volume = int(base_volume * 0.3)
            
        return base_volume
    
    def assess_competition(self, keyword: str, keyword_type: str) -> str:
        """Assess competition level for a keyword."""
        import random
        random.seed(hash(keyword + 'competition') % 2**32)
        
        if keyword_type == 'short-tail':
            # Short-tail keywords are usually more competitive
            levels = ['High', 'High', 'High', 'Medium', 'Medium']
        else:
            # Long-tail keywords are less competitive
            levels = ['Low', 'Low', 'Medium', 'Medium', 'High']
            
        return random.choice(levels)
    
    def calculate_relevance_score(self, keyword: str, seed_keywords: List[str]) -> float:
        """Calculate relevance score based on seed keywords."""
        if not seed_keywords:
            return 0.5
        
        keyword_lower = keyword.lower()
        matches = sum(1 for seed in seed_keywords if seed.lower() in keyword_lower)
        
        # Base score from matches
        base_score = min(matches / len(seed_keywords), 1.0) * 0.7
        
        # Bonus for exact match
        for seed in seed_keywords:
            if seed.lower() == keyword_lower:
                base_score += 0.3
                break
        
        return round(min(base_score, 1.0), 2)
    
    def generate_variations(self, seed_keyword: str, num_variations: int = 10) -> List[str]:
        """Generate keyword variations from a seed keyword."""
        variations = set()
        variations.add(seed_keyword.lower())
        
        # Add question-based variations
        for question_word in self.QUESTION_WORDS[:5]:
            variations.add(f"{question_word} {seed_keyword}")
            variations.add(f"{question_word} does {seed_keyword} work")
        
        # Add intent-based variations
        for intent, modifiers in self.INTENT_MODIFIERS.items():
            for modifier in modifiers[:3]:
                variations.add(f"{modifier} {seed_keyword}")
                variations.add(f"{seed_keyword} {modifier}")
        
        # Add long-tail patterns
        targets = ['beginners', 'professionals', 'small business', 'enterprise', 'students']
        features = ['automation', 'analytics', 'integration', 'security', 'performance']
        years = ['2024', '2025']
        competitors = ['competitor A', 'competitor B', 'alternative']
        
        for pattern in self.LONG_TAIL_PATTERNS:
            variation = pattern.format(
                keyword=seed_keyword,
                target=targets[0],
                year=years[0],
                competitor=competitors[0],
                feature=features[0]
            )
            variations.add(variation)
        
        # Limit to requested number
        result = list(variations)[:num_variations]
        return result
    
    def expand_to_long_tail(self, short_keywords: List[str]) -> List[str]:
        """Expand short-tail keywords into long-tail variations."""
        long_tail_keywords = set()
        
        for keyword in short_keywords:
            # Add prepositions and connectors
            connectors = ['for', 'with', 'without', 'using', 'through', 'via', 'in', 'at', 'on']
            targets = ['beginners', 'experts', 'businesses', 'startups', 'enterprises', 
                      'marketing', 'sales', 'development', 'design', 'analysis']
            
            for connector in connectors:
                for target in targets[:5]:
                    long_tail_keywords.add(f"{keyword} {connector} {target}")
            
            # Add action phrases
            actions = ['how to use', 'best practices for', 'tips for', 'guide to', 
                      'examples of', 'benefits of', 'importance of']
            for action in actions:
                long_tail_keywords.add(f"{action} {keyword}")
        
        return list(long_tail_keywords)
    
    def process_keywords(self, keywords: List[str], seed_keywords: Optional[List[str]] = None) -> List[KeywordData]:
        """Process a list of keywords and return detailed analysis."""
        results = []
        seed_list = seed_keywords or keywords
        
        for keyword in keywords:
            keyword_type, word_count = self.analyze_keyword_length(keyword)
            volume = self.estimate_search_volume(keyword, keyword_type)
            competition = self.assess_competition(keyword, keyword_type)
            relevance = self.calculate_relevance_score(keyword, seed_list)
            
            keyword_data = KeywordData(
                keyword=keyword,
                type=keyword_type,
                word_count=word_count,
                search_volume_estimate=volume,
                competition_level=competition,
                relevance_score=relevance
            )
            results.append(keyword_data)
        
        self.keywords = results
        return results
    
    def filter_by_type(self, keyword_type: str) -> List[KeywordData]:
        """Filter keywords by type (short-tail or long-tail)."""
        return [kw for kw in self.keywords if kw.type == keyword_type]
    
    def filter_by_competition(self, competition_level: str) -> List[KeywordData]:
        """Filter keywords by competition level."""
        return [kw for kw in self.keywords if kw.competition_level == competition_level]
    
    def get_top_keywords(self, n: int = 10, sort_by: str = 'search_volume') -> List[KeywordData]:
        """Get top N keywords sorted by specified metric."""
        if sort_by == 'search_volume':
            sorted_keywords = sorted(self.keywords, key=lambda x: x.search_volume_estimate, reverse=True)
        elif sort_by == 'relevance':
            sorted_keywords = sorted(self.keywords, key=lambda x: x.relevance_score, reverse=True)
        elif sort_by == 'word_count':
            sorted_keywords = sorted(self.keywords, key=lambda x: x.word_count)
        else:
            sorted_keywords = self.keywords
        
        return sorted_keywords[:n]
    
    def export_to_json(self, filename: str) -> None:
        """Export keywords to JSON file."""
        data = [kw.to_dict() for kw in self.keywords]
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"Keywords exported to {filename}")
    
    def export_to_csv(self, filename: str) -> None:
        """Export keywords to CSV file."""
        import csv
        if not self.keywords:
            print("No keywords to export")
            return
            
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Keyword', 'Type', 'Word Count', 'Search Volume', 'Competition', 'Relevance Score'])
            for kw in self.keywords:
                writer.writerow([kw.keyword, kw.type, kw.word_count, kw.search_volume_estimate, 
                               kw.competition_level, kw.relevance_score])
        print(f"Keywords exported to {filename}")
    
    def display_summary(self) -> None:
        """Display a summary of the keyword analysis."""
        if not self.keywords:
            print("No keywords analyzed yet.")
            return
        
        total = len(self.keywords)
        short_tail = len([kw for kw in self.keywords if kw.type == 'short-tail'])
        long_tail = len([kw for kw in self.keywords if kw.type == 'long-tail'])
        
        avg_volume = sum(kw.search_volume_estimate for kw in self.keywords) / total
        avg_relevance = sum(kw.relevance_score for kw in self.keywords) / total
        
        competition_counts = Counter(kw.competition_level for kw in self.keywords)
        
        print("\n" + "="*60)
        print("KEYWORD ANALYSIS SUMMARY")
        print("="*60)
        print(f"Total Keywords: {total}")
        print(f"Short-tail Keywords: {short_tail} ({short_tail/total*100:.1f}%)")
        print(f"Long-tail Keywords: {long_tail} ({long_tail/total*100:.1f}%)")
        print(f"Average Search Volume: {avg_volume:,.0f}")
        print(f"Average Relevance Score: {avg_relevance:.2f}")
        print("\nCompetition Breakdown:")
        for level, count in sorted(competition_counts.items()):
            print(f"  {level}: {count} ({count/total*100:.1f}%)")
        print("="*60 + "\n")


def main():
    """Main function for command-line interface."""
    parser = argparse.ArgumentParser(description='Keyword Planner Tool for Short and Long-Tail Keywords')
    parser.add_argument('--input', '-i', type=str, help='Input file with keywords (one per line)')
    parser.add_argument('--seed', '-s', type=str, nargs='+', help='Seed keywords for planning')
    parser.add_argument('--generate', '-g', type=str, help='Generate variations from a seed keyword')
    parser.add_argument('--expand', '-e', action='store_true', help='Expand short-tail to long-tail')
    parser.add_argument('--output', '-o', type=str, help='Output file (JSON or CSV)')
    parser.add_argument('--filter-type', '-t', type=str, choices=['short-tail', 'long-tail'], 
                       help='Filter by keyword type')
    parser.add_argument('--filter-competition', '-c', type=str, choices=['Low', 'Medium', 'High'],
                       help='Filter by competition level')
    parser.add_argument('--top', '-n', type=int, default=10, help='Show top N keywords')
    parser.add_argument('--sort', type=str, choices=['search_volume', 'relevance', 'word_count'],
                       default='search_volume', help='Sort criteria')
    
    args = parser.parse_args()
    
    planner = KeywordPlanner()
    
    # Generate variations from seed
    if args.generate:
        print(f"Generating variations for: {args.generate}")
        variations = planner.generate_variations(args.generate, num_variations=20)
        keywords = variations
    # Read from input file
    elif args.input:
        with open(args.input, 'r') as f:
            keywords = [line.strip() for line in f if line.strip()]
    # Use seed keywords
    elif args.seed:
        keywords = args.seed
    else:
        # Demo mode with sample keywords
        print("Running in demo mode with sample keywords...")
        sample_seeds = ['digital marketing', 'SEO', 'content strategy', 'social media']
        keywords = []
        for seed in sample_seeds:
            keywords.extend(planner.generate_variations(seed, num_variations=15))
    
    # Expand to long-tail if requested
    if args.expand:
        short_keywords = [kw for kw in keywords if len(kw.split()) <= 2]
        long_tail_expansions = planner.expand_to_long_tail(short_keywords)
        keywords = list(set(keywords + long_tail_expansions))
        print(f"Expanded to {len(keywords)} total keywords")
    
    # Process keywords
    seed_list = args.seed if args.seed else keywords
    results = planner.process_keywords(keywords, seed_keywords=seed_list)
    
    # Apply filters
    if args.filter_type:
        results = planner.filter_by_type(args.filter_type)
        print(f"Filtered to {len(results)} {args.filter_type} keywords")
    
    if args.filter_competition:
        results = planner.filter_by_competition(args.filter_competition)
        print(f"Filtered to {len(results)} {args.filter_competition} competition keywords")
    
    # Display summary
    planner.display_summary()
    
    # Display top keywords
    print(f"\nTOP {args.top} KEYWORDS (sorted by {args.sort}):")
    print("-" * 80)
    top_keywords = planner.get_top_keywords(args.top, sort_by=args.sort)
    print(f"{'Keyword':<40} {'Type':<12} {'Volume':<10} {'Competition':<12} {'Relevance':<10}")
    print("-" * 80)
    for kw in top_keywords:
        print(f"{kw.keyword:<40} {kw.type:<12} {kw.search_volume_estimate:<10,} {kw.competition_level:<12} {kw.relevance_score:<10.2f}")
    
    # Export if output file specified
    if args.output:
        if args.output.endswith('.json'):
            planner.export_to_json(args.output)
        elif args.output.endswith('.csv'):
            planner.export_to_csv(args.output)
        else:
            print("Unsupported file format. Please use .json or .csv extension.")


if __name__ == '__main__':
    main()
