# Architecture notes

This document describes the scaffold layout, security decisions, and extension points.

- Use GitHub Secrets for credentials (names suggested in README).
- Plugin loader MUST be extended with signature verification and sandboxing before production use.
- The scaffold uses SQLite for local testing. For multi-tenant production use Supabase or managed DB.
