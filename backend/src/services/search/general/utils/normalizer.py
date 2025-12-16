class Normalizer:
    @staticmethod
    def normalize_results(values):
        return [v for v in values if v is not None]
