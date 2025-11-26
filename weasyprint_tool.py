from weasyprint import HTML, CSS
from pydantic import BaseModel
from typing import Optional
# from strands_agents.tools.toolkit import Toolkit


class Toolkit:
    def __init__(self):
        pass

    # Strands normally exposes this to register tools.
    # But for your local testing, it can be a no-op.
    def register(self, fn, name=None, description=None):
        print(f"[DummyToolkit] Registered tool: {name}")
        return fn
class PDFOptions(BaseModel):
    html: str
    css: Optional[str] = ""
    page_size: Optional[str] = "A4"
    margin: Optional[str] = "1cm"

class WeasyPrintToolkit(Toolkit):
    def __init__(self):
        super().__init__()

        # Register the tool
        self.register(
            self.html_to_pdf,
            name="html_to_pdf",
            description=(
                "Convert HTML content to a PDF document with a default "
                " theme. You can provide custom CSS "
                "to override the default styling."
            ),
        )   
    async def html_to_pdf(self,
        data: PDFOptions
    ) -> bytes:
        """
        HTML → PDF converter using WeasyPrint.
        Includes a default saffron/orange Bhagva theme unless custom CSS is provided.
        Returns PDF as bytes.
        """

        # Base page dimensions
        base_css = f"""
        @page {{
            size: {data.page_size};
            margin: {data.margin};
        }}
        """

        # Default Bhagva (Saffron) theme
        default_theme = """
        /* --- Bhagva Saffron Theme --- */

        html, body {
            font-family: "DejaVu Sans", sans-serif;
            background-color: #FFF9F0;            /* very light saffron */
            color: #4A2C00;                       /* temple brown */
            line-height: 1.6;
            font-size: 14px;
        }

        h1, h2, h3, h4 {
            color: #FF6A00;                       /* deep saffron */
            margin-bottom: 0.4em;
            font-weight: 700;
        }

        h1 {
            border-bottom: 2px solid #FFA500;     /* kesariya */
            padding-bottom: 6px;
        }

        p {
            margin: 0.4em 0;
        }

        /* Cards / Boxes */
        .box, .card {
            background: #FFF3E0;                  /* light saffron highlight */
            border-left: 4px solid #FF6A00;
            padding: 10px 12px;
            margin: 12px 0;
            border-radius: 4px;
        }

        /* Tables */
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 12px 0;
            font-size: 13px;
        }

        th {
            background-color: #FF6A00;
            color: white;
            padding: 6px;
            text-align: left;
        }

        td {
            border: 1px solid #FFA500;
            padding: 6px;
        }

        /* Highlight class */
        .highlight {
            background-color: #FFE0B2;
            padding: 4px 6px;
            border-radius: 3px;
        }
        """

        # Combine: base page CSS + default theme + user CSS (if any)
        final_css = base_css + (data.css if data.css.strip() else default_theme)

        pdf_bytes = HTML(
            string=data.html
        ).write_pdf(
            stylesheets=[CSS(string=final_css)]
        )

        return pdf_bytes



