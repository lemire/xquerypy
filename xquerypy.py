#!/usr/bin/env python3
"""
Simple XQuery runner for XML files using SaxonC-HE via Python.

Requirements:
    pip install saxonche

SaxonC-HE is the official, free, high-performance XQuery/XSLT 3.1 processor
from Saxonica. It has no practical limitations for most use cases.
"""

from saxonche import PySaxonProcessor
import sys
import argparse
import os

def run_xquery(xml_path: str, xquery_source: str, query_file: str = None) -> str:
    """
    Execute an XQuery and return the result as a string.
    
    Parameters
    ----------
    xml_path: path to the source XML file
    xquery_source: the XQuery code as a string (used if query_file is None)
    query_file: path to a .xquery or .xq file (optional)
    
    Returns
    -------
    Result of the XQuery as string
    """
    # Start the Saxon processor (license=False → Home Edition, which is free)
    with PySaxonProcessor(license=False) as proc:
        
        # Load the XML document
        xml_node = proc.parse_xml(xml_file_name=xml_path)
        if xml_node is None:
            raise ValueError(f"Could not parse XML file: {xml_path}")
        
        # Create an XQuery processor
        xquery_proc = proc.new_xquery_processor()
        
        # Set the context item (the XML document we are querying)
        xquery_proc.set_context(xdm_item=xml_node)
        
        # Load query either from string or from file
        if query_file:
            if not os.path.isfile(query_file):
                raise FileNotFoundError(f"XQuery file not found: {query_file}")
            with open(query_file, 'r', encoding='utf-8') as f:
                query_content = f.read()
            xquery_proc.set_query_content(query_content)
        else:
            xquery_proc.set_query_content(xquery_source)
        
        # Run the query
        result = xquery_proc.run_query_to_string()
        
        if xquery_proc.exception_occurred:
            err = xquery_proc.get_error_message()
            raise RuntimeError(f"XQuery error: {err}")
        
        return result


def main():
    parser = argparse.ArgumentParser(
        description="Execute an XQuery on an XML file using SaxonC-HE"
    )
    parser.add_argument("xml", help="Path to the input XML file")
    parser.add_argument("-q", "--query", help="XQuery as a string")
    parser.add_argument("-f", "--file", help="Path to .xquery file")
    parser.add_argument("-o", "--output", help="Write result to this file (default: print to stdout)")

    args = parser.parse_args()

    if not args.query and not args.file:
        parser.error("You must provide either --query or --file")

    if args.query and args.file:
        parser.error("Options --query and --file are mutually exclusive")

    try:
        result = run_xquery(
            xml_path=args.xml,
            xquery_source=args.query,
            query_file=args.file
        )
        
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(result)
            print(f"Result written to {args.output}")
        else:
            print(result)

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()