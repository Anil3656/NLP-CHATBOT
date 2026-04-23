from transformers import BlenderbotTokenizer, BlenderbotForConditionalGeneration
import torch

MODEL_NAME = "facebook/blenderbot-400M-distill"

class Chatbot:
    def __init__(self):
        self.tokenizer = None
        self.model = None
        self.conversation_history = []

    def load_model(self):
        """Load the HuggingFace model and tokenizer."""
        self.tokenizer = BlenderbotTokenizer.from_pretrained(MODEL_NAME)
        self.model = BlenderbotForConditionalGeneration.from_pretrained(MODEL_NAME)
        self.model.eval()

    def is_loaded(self):
        return self.model is not None and self.tokenizer is not None

    def generate_response(self, user_input: str) -> str:
        """Generate a response for the given user input."""
        if not self.is_loaded():
            raise RuntimeError("Model is not loaded. Call load_model() first.")

        # Append user message to conversation history
        self.conversation_history.append(user_input)

        # BlenderBot uses a flat conversation string
        conversation_text = "  ".join(self.conversation_history)

        # Tokenize input
        inputs = self.tokenizer(
            conversation_text,
            return_tensors="pt",
            truncation=True,
            max_length=128
        )

        # Generate response
        with torch.no_grad():
            output_ids = self.model.generate(
                **inputs,
                max_new_tokens=128,
                num_beams=4,
                early_stopping=True,
            )

        # Decode response
        response = self.tokenizer.decode(output_ids[0], skip_special_tokens=True)

        # Append bot response to history
        self.conversation_history.append(response)

        # Keep history manageable (last 6 turns = 3 exchanges)
        if len(self.conversation_history) > 6:
            self.conversation_history = self.conversation_history[-6:]

        return response

    def reset_history(self):
        """Clear conversation history."""
        self.conversation_history = []