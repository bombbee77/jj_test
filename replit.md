# Overview

This is a Korean acrostic poem generator application built with Streamlit and powered by Google's Gemini AI. The application allows users to input Korean words and generates traditional N-line acrostic poems (N행시) where each line begins with the corresponding syllable from the input word. The app focuses on Korean language processing, extracting Korean syllables and creating meaningful, aesthetically pleasing poetry.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Streamlit for web interface
- **Design Pattern**: Single-page application with immediate feedback
- **User Flow**: Simple input form → syllable extraction → poem generation → display results

## Backend Architecture
- **Language**: Python
- **Structure**: Monolithic application in single file (app.py)
- **Core Components**:
  - Korean text processing module for syllable extraction
  - AI integration service for poem generation
  - Streamlit interface handlers

## Text Processing System
- **Korean Syllable Extraction**: Uses Unicode ranges (U+AC00-U+D7AF) to identify and extract Korean Hangul syllables
- **Text Cleaning**: Regex-based filtering to remove non-Korean characters
- **Input Validation**: Ensures only valid Korean text is processed

## AI Integration
- **Model**: Google Gemini 2.5 Flash for natural language generation
- **Prompt Engineering**: Structured prompts with specific formatting rules for acrostic poems
- **Response Processing**: Direct text output with bracket formatting for syllable emphasis

## Configuration Management
- **API Keys**: Environment variable-based configuration for Gemini API access
- **Error Handling**: Graceful degradation with user-friendly error messages

# External Dependencies

## AI Services
- **Google Gemini API**: Primary AI service for poem generation using the `google.genai` client library
- **Model Used**: gemini-2.5-flash for text generation tasks

## Development Framework
- **Streamlit**: Web application framework for rapid prototyping and deployment
- **Python Standard Library**: 
  - `os` for environment variable access
  - `re` for regular expression-based text processing

## Language Processing
- **Unicode Ranges**: Korean Hangul syllables (U+AC00-U+D7AF) for character validation
- **Regex Patterns**: Custom patterns for Korean text extraction and cleaning

## Environment Configuration
- **GEMINI_API_KEY**: Required environment variable for Google AI service authentication
- **Fallback Handling**: Default key configuration for development environments