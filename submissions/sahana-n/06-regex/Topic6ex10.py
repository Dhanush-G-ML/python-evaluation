import re

# Sentinel object to distinguish missing keys from None or falsy values like 0
_MISSING = object()

# Regex pattern supporting optional whitespace, dotted paths, filters, and arguments
PLACEHOLDER_PATTERN = re.compile(
    r"\{\{\s*"
    r"(?P<path>[A-Za-z_][\w.]*)"
    r"(?:\s*\|\s*(?P<filter>\w+)(?::(?P<arg>[^}]*?))?)?"
    r"\s*\}\}"
)


def _lookup(context, path):
  """Traverse nested dictionaries using a dotted path."""
  current = context
  for part in path.split("."):
    if isinstance(current, dict) and part in current:
      current = current[part]
    else:
      return _MISSING
  return current


def find_placeholders(template):
  """Return a list of placeholder paths in order of appearance."""
  return [match.group("path") for match in PLACEHOLDER_PATTERN.finditer(template)]


def render(template, context):
  """Render the template with context, returning (rendered_text, missing_paths)."""
  missing = []

  def replace_match(match):
    path = match.group("path")
    filt = match.group("filter")
    arg = match.group("arg")

    value = _lookup(context, path)

    # Handle missing values
    if value is _MISSING:
      if filt == "default" and arg is not None:
        return arg
      missing.append(path)
      return match.group(0)

    # Convert valid values (including 0, False, None) to string
    result = str(value)

    # Apply formatting filters
    if filt == "upper":
      return result.upper()
    elif filt == "lower":
      return result.lower()
    elif filt == "title":
      return result.title()

    return result

  rendered_text = PLACEHOLDER_PATTERN.sub(replace_match, template)
  return rendered_text, missing


if __name__ == "__main__":
  template = (
      "Hello {{ user.name|title }}, you have {{ count }} new messages.\nYour"
      " plan: {{plan|upper}}. Coupon: {{ coupon|default:none }}. Account: {{"
      " account.id }}."
  )
  context = {"user": {"name": "asha nair"}, "count": 3, "plan": "pro"}

  placeholders = find_placeholders(template)
  rendered, missing_list = render(template, context)

  print(f"Placeholders: {placeholders}")
  print(rendered)
  print(f"Missing: {missing_list}")
