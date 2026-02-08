def compare_products(prod1_features, prod2_features):
    """
    Compare two lists of features and return a simple analysis.
    """

    # Logic : Simply counting features based on commas
    analysis = {
        "p1.count": len(prod1_features.split(',')),
        "p2.count": len(prod2_features.split(',')),
        "advice": "Product 1 seems more complete" if len(prod1_features) > len(prod2_features) else "Product 2 looks better",
    }

    return analysis