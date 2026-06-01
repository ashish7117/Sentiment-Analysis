"""
Demo data module - provides sample posts when web scraping fails
"""

def get_demo_data(search_term):
    """
    Returns sample demo posts for testing sentiment analysis
    """
    demo_posts = {
        "python": [
            ("Reddit", "Python is an amazing programming language for beginners"),
            ("Twitter", "Just learned Python and I love it! So powerful and easy to use"),
            ("Quora", "Python is the best language for data science and machine learning"),
            ("Facebook", "Python programming community is very supportive and helpful"),
            ("Reddit", "Python changed my career completely"),
        ],
        "ai": [
            ("Reddit", "AI is transforming the future of technology"),
            ("Twitter", "Excited about recent breakthroughs in artificial intelligence"),
            ("Quora", "AI is making everyday tasks easier and more efficient"),
            ("Facebook", "AI technology is impressive but we need ethical guidelines"),
            ("Reddit", "Machine learning and AI are the future"),
        ],
        "machine learning": [
            ("Reddit", "Machine learning is fascinating and powerful"),
            ("Twitter", "Just completed my machine learning course and feeling great"),
            ("Quora", "Machine learning is revolutionizing industries"),
            ("Facebook", "Machine learning algorithms are incredibly useful"),
            ("Reddit", "Deep learning is advancing faster than ever"),
        ],
        "blockchain": [
            ("Reddit", "Blockchain technology has huge potential for the future"),
            ("Twitter", "Cryptocurrency and blockchain are changing finance"),
            ("Quora", "Blockchain is more than just cryptocurrency"),
            ("Facebook", "Blockchain technology is secure and innovative"),
            ("Reddit", "The future of blockchain looks very promising"),
        ],
        "deep learning": [
            ("Reddit", "Deep learning models are becoming more sophisticated"),
            ("Twitter", "Deep learning achievements are impressive and exciting"),
            ("Quora", "Deep learning is pushing the boundaries of AI"),
            ("Facebook", "Neural networks and deep learning are amazing"),
            ("Reddit", "Deep learning applications are endless"),
        ],
        "data science": [
            ("Reddit", "Data science is an incredibly rewarding field"),
            ("Twitter", "Learning data science has opened so many opportunities"),
            ("Quora", "Data science skills are highly in demand"),
            ("Facebook", "Data science helps businesses make better decisions"),
            ("Reddit", "Python and R are great for data science"),
        ]
    }
    
    # Return demo data for the search term, or default data
    search_lower = search_term.lower()
    if search_lower in demo_posts:
        return demo_posts[search_lower]
    
    # Default fallback data
    return [
        ("Reddit", f"This is demo data about {search_term}. Web scraping is experiencing timeouts."),
        ("Twitter", f"Demo tweet about {search_term}. This is sample text for sentiment analysis."),
        ("Quora", f"Demo answer about {search_term}. Testing sentiment analysis functionality."),
        ("Facebook", f"Demo post about {search_term}. Sample data when scraper fails."),
        ("Reddit", f"Another demo post about {search_term}. This helps test the system."),
    ]
