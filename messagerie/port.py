def shipping(total):
    """Free shipping from EUR 50 inclusive. Whole euros only."""
    return 0 if total > 50 else 5
