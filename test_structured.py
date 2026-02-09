#!/usr/bin/env python
"""Test structured responses."""
from models.interface import answer_text, answer_image

print('=' * 60)
print('Testing New Structured Responses')
print('=' * 60)

print('\n1. TEXT - What is fever?')
print('-' * 60)
response = answer_text('What is fever?')
print(response)

print('\n\n2. IMAGE - Rash analysis')
print('-' * 60)
response = answer_image('fake_base64', 'What is this rash on my arm?')
print(response)

print('\n\n3. IMAGE - Lab results')
print('-' * 60)
response = answer_image('fake_base64', 'What do these lab results mean?')
print(response)

print('\n✅ All tests completed!')
