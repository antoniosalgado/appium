import os
import cv2
import nltk
from nltk.corpus import wordnet
from nltk.stem import PorterStemmer

class ComponentFinder:
    def __init__(self, template_dir='template_images'):
        self.template_dir = template_dir
        self.stemmer = PorterStemmer()
        self._download_nltk_data()

    def _download_nltk_data(self):
        """Downloads necessary NLTK data if not already present."""
        try:
            nltk.data.find('corpora/wordnet')
        except LookupError:
            nltk.download('wordnet')
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')

    def get_synonyms(self, word):
        """Gets synonyms for a word using WordNet."""
        synonyms = set()
        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                synonyms.add(lemma.name())
        return list(synonyms)

    def find_component_image(self, component_name):
        """
        Finds the best matching template image for a given component name.
        """
        component_stem = self.stemmer.stem(component_name.lower())
        best_match = None
        highest_score = 0

        for filename in os.listdir(self.template_dir):
            if filename.endswith(('.png', '.jpg', '.jpeg')):
                template_name = os.path.splitext(filename)[0]
                template_stem = self.stemmer.stem(template_name.lower())

                # Check for direct match, synonym match, or substring match
                if component_stem == template_stem or component_stem in self.get_synonyms(template_name) or component_stem in template_stem:
                    score = 1  # Simple scoring for now
                    if score > highest_score:
                        highest_score = score
                        best_match = os.path.join(self.template_dir, filename)

        return best_match

    def find_component_on_screen(self, screenshot_path, component_name):
        """
        Finds a component on the screen using template matching with OpenCV.
        """
        template_path = self.find_component_image(component_name)
        if not template_path:
            return None

        screenshot = cv2.imread(screenshot_path, cv2.IMREAD_UNCHANGED)
        template = cv2.imread(template_path, cv2.IMREAD_UNCHANGED)

        result = cv2.matchTemplate(screenshot, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

        if max_val > 0.8:  # Confidence threshold
            return max_loc
        return None
