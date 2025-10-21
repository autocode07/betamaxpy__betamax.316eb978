# -*- coding: utf-8 -*-
import sys

from .base import BaseMatcher

try:
    from urlparse import parse_qs, urlparse
except ImportError:
    from urllib.parse import parse_qs, urlparse


isPY2 = (2, 6) <= sys.version_info < (3, 0)


class QueryMatcher(BaseMatcher):
    name = 'query'

    def to_dict(self, query):
        """Turn the query string into a dictionary."""
        return parse_qs(query)

    def match(self, request, recorded_request):
        request_query = urlparse(request.url).query
        recorded_query = urlparse(recorded_request.url).query
        
        return self.to_dict(request_query) == self.to_dict(recorded_query)
