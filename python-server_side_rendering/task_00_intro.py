#!/usr/bin/python3
"""Module for generating personalized invitation files from a template."""

import logging
import os


def generate_invitations(template, attendees):
    """Generate personalized invitation files from a template and attendee list.

    Args:
        template (str): Template string containing placeholders.
        attendees (list): List of dictionaries containing attendee details.
    """
    if not isinstance(template, str):
        logging.error("Invalid input: template must be a string.")
        return

    if (
        not isinstance(attendees, list)
        or not all(isinstance(attendee, dict) for attendee in attendees)
    ):
        logging.error(
            "Invalid input: attendees must be a list of dictionaries."
        )
        return

    if not template.strip():
        logging.error("Template is empty, no output files generated.")
        return

    if not attendees:
        logging.error("No data provided, no output files generated.")
        return

    placeholders = ["name", "event_title", "event_date", "event_location"]

    for idx, attendee in enumerate(attendees, start=1):
        processed_template = template
        for key in placeholders:
            value = attendee.get(key)
            if value is None:
                value = "N/A"
            processed_template = processed_template.replace(
                f"{{{key}}}", str(value)
            )

        output_filename = f"output_{idx}.txt"
        try:
            if os.path.exists(output_filename):
                logging.warning(
                    "%s already exists. Overwriting.", output_filename
                )
            with open(output_filename, "w", encoding="utf-8") as output_file:
                output_file.write(processed_template)
        except Exception as exc:
            logging.error("Error writing to %s: %s", output_filename, exc)
