from __future__ import annotations


def kmp_string_match(needle: str, haystack: str) -> int | None:
    """
    The Knuth-Morris-Pratt algorithm finds an occurrence of the specified needle string
    in the haystack string. To do this, we compute a failure table. Next, we iterate
    across the string, keeping track of a candidate start point and length matched so
    far. Whenever a match occurs, we update the length of the match we've made. On a
    failure, we update these values by trying to preserve the maximum proper border
    of the string we were able to manage by that point.

    kmp_string_match("0101", "0011001011") == 5
    """
    # Create the failure table. For an empty needle this stays a single zero,
    # which is the longest proper border of a length-zero prefix.
    # lps[i] is the longest proper prefix of needle[: i + 1] that is also a suffix.
    # fail[0] is padding so the search loop can read fail[match] as that border
    # length for needle[:match].
    lps: list[int] = [0] * len(needle)
    length = 0
    i = 1
    while i < len(needle):
        # length is the current border candidate for the prefix ending at i - 1.
        if needle[i] == needle[length]:
            # The next character continues that border, so extend it by one to
            # get the longest proper border of needle[: i + 1].
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            # The candidate border cannot be extended, so fall back to the
            # longest proper border of that border and try again.
            length = lps[length - 1]
        else:
            # A prefix whose candidate border is empty has no proper border.
            lps[i] = 0
            i += 1
    fail: list[int] = [0, *lps]

    # Keep track of the start index and next match position, both of which
    # start at zero since our candidate match is at the beginning and is trying
    # to match the first character.
    index = 0
    match = 0
    while index + match < len(haystack):
        # If the current char matches the expected char, bump up the match index.
        if match < len(needle) and haystack[index + match] == needle[match]:
            match += 1
            if match == len(needle):
                assert isinstance(index, int)
                return index

        # Otherwise, we need to look at the fail table to determine what to do next.

        # If we couldn't match the first character, then just advance the
        # start index.  We need to try again.
        elif match == 0:
            index += 1

        # Otherwise, see how much we need to skip forward before we have
        # another feasible match.
        else:
            index += match - fail[match]
            match = fail[match]
    return None
