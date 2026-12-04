"""Search-engine text: page titles, Google summaries and photo descriptions.

Kept separate from content.json so the original portfolio text stays as is.
"""

SITE = 'https://www.davidhose.com'
PERSON = {
    'name': 'David Hose',
    'job': 'Icon Designer',
    'city': 'Seattle',
    'region': 'WA',
    'email': 'david_hose@comcast.net',
    'same_as': ['https://www.linkedin.com/in/david-hose-41046a10', 'https://instagram.com/davidhose333'],
    'description': 'Icon designer, icon specialist and illustrator in Seattle.',
    'knows_about': ['Iconography', 'Icon design', 'Icon systems', 'Product icons', 'Emoji design',
                    'Visual design', 'Illustration', 'Vector illustration', 'Microsoft Fluent Design'],
    'image': '/images/david-hose-portrait-2.webp',
}

HOME_TITLE = 'David Hose | Icon Designer & Illustrator, Seattle'
HOME_DESC = ('David Hose is a Seattle icon designer and icon specialist. Product icons, icon systems, '
             'and emoji for Microsoft Office, Windows, Visual Studio, and Azure.')
ABOUT_DESC = ('Seattle-based icon designer and icon specialist creating clear, consistent product icons '
              'and icon systems at scale, from first sketch to production-ready assets.')
PERSONAL_TITLE = 'Personal Projects | David Hose'
ABOUT_TITLE = 'About David Hose | Icon Designer, Seattle'

# Page titles where the on-page name is too short to search for.
TITLES = {
    'win10emoji': 'Windows 10 Emoji Design',
    'tipillustrations': 'Windows 10 Tips App Illustrations',
    'wallpaper': 'Microsoft Ninja Cat Holiday Wallpapers',
    'ai-gateway': 'Azure AI Gateway Product Icon',
    'azure-sre-agent': 'Azure SRE Agent Product Icon',
    'azure-business-process-tracking': 'Azure Business Process Tracking Icon',
    'figma-plugin-icons': 'Microsoft Figma Plugin Icons',
    'marketplace-python-data-science': 'Python Data Science Extension Icon for VS Code',
    'ubc-team-kit': 'Union Bay Cycling Team Kit Design',
    'beach': 'Beach Photography',
    'clouds': 'Cloud Photography',
    'night': 'Night Photography',
    'sunset': 'Sunset Photography',
}

# Google summaries (about 150 characters, full sentences).
DESCS = {
    'visual-studio-2026-product-icon': 'How David Hose evolved the Visual Studio 2026 product icon, keeping its familiar infinity symbol while aligning it with Microsoft’s product icon system.',
    'marketplace-python-data-science': 'A distinctive icon for the Python Data Science extension in the Visual Studio Code Marketplace, designed by icon designer David Hose.',
    'azure-devops-iconography-update': 'Refreshing the Azure DevOps product and navigation icons to match Microsoft’s current Fluent iconography. Icon design by David Hose.',
    'visual-studio-ui-icon-updates': 'Bringing more than 4,500 Visual Studio UI icons in line with Microsoft Fluent design: an icon system project by David Hose.',
    'azure-sre-agent': 'Designing the Azure SRE Agent product icon in two weeks for its public announcement at Microsoft Build 2025. Icon design by David Hose.',
    'azure-business-process-tracking': 'A distinctive product icon for Microsoft Azure Business Process Tracking, designed by Seattle icon designer David Hose.',
    'figma-plugin-icons': 'A family of Microsoft Fluent-style icons for a series of Figma plugins: a shared hexagon with a monoline symbol for each feature. By David Hose.',
    'ai-gateway': 'A product icon for Microsoft’s AI Gateway, a managed Azure service that connects apps with AI models and tools. Icon design by David Hose.',
    'win10emoji': 'David Hose helped design more than 450 emoji for Windows 10 with the Windows Design Group and the studio Always with Honor.',
    'microsoft-office-application-icons': 'Redesigning the Microsoft Office application icons as one cohesive icon system for more than a billion customers. Icon design by David Hose.',
    'feicons': 'Refreshing the Windows 10 File Explorer icon library, from an audit of every icon to final pixel-optimized sizes. Icon design by David Hose.',
    'wallpaper': 'A series of holiday desktop wallpapers starring Microsoft’s Ninja Cat mascot, illustrated for the Microsoft Store. By David Hose.',
    'tipillustrations': 'Illustrations for the Windows 10 Tips app that help people discover and use key Windows features. Illustration by David Hose.',
    'sony-a7iii-vector-illustration': 'A detailed vector illustration of the Sony A7 III camera, built from a monoline sketch into full color by illustrator David Hose.',
    'ubc-team-kit': 'The 2026 Union Bay Cycling race kit: jersey and bib shorts with bold diagonal color blocks. Cycling kit design by David Hose.',
    'beach': 'Beach and coastline photography by Seattle designer David Hose: open water, shifting light, and endless texture in the sand and waves.',
    'clouds': 'Cloud and sky photography by Seattle designer David Hose. Clouds are always changing, and that’s what draws him to them.',
    'night': 'Night photography by David Hose: the Seattle skyline, the full moon, fireworks, the northern lights and light painting.',
    'sunset': 'Sunset photography over beaches, fields and forests by Seattle designer David Hose.',
}

# Descriptions for images that have no caption (read by search engines and screen readers).
ALTS = {
    '/images/visual-studio-2026-product-icon/10-visual-studio-product-icon-context.webp': 'The new Visual Studio 2026 product icon on the Visual Studio website',
    '/images/azure-sre-agent/03-sre-agent-final.webp': 'Final Azure SRE Agent product icon',
    '/images/figma-plugin-icons/05-microsoft-figma-plugin-icons-highlight.webp': 'Figma plugin icon: a hexagon badge with a rainbow border',
    '/images/sony-a7iii-vector-illustration/02-sonya7iii-monolinecolor.png': 'Sony A7 III camera vector illustration, monoline drawing with color lens',
    '/images/ubc-team-kit/01-front.webp': 'Union Bay Cycling long-sleeve jersey design, front',
    '/images/ubc-team-kit/02-back.webp': 'Union Bay Cycling long-sleeve jersey design, back',
    '/images/ubc-team-kit/03-bibs.webp': 'Union Bay Cycling bib shorts design, side and back',
    '/images/ubc-team-kit/04-jersey-front.webp': 'Union Bay Cycling short-sleeve jersey mockup, front',
    '/images/ubc-team-kit/05-jersery-back.webp': 'Union Bay Cycling short-sleeve jersey mockup, back',
    '/images/ubc-team-kit/06-bibs.webp': 'Union Bay Cycling bib shorts mockups from four angles',
    '/images/beach/01-dsc0201.jpg': 'Three friends posing on driftwood at a pebble beach',
    '/images/beach/02-2fe37670-88a0-4826-9dce-6a20a5572f1d.webp': 'Smooth round stones on a beach under a clear blue sky',
    '/images/beach/03-dsc03559.webp': 'People walking a misty beach below tall sea stacks',
    '/images/beach/04-dsc03775.webp': 'Sunlight glinting on rippled sand and shallow water',
    '/images/beach/05-img-0314.webp': 'Giant soap bubbles drifting over a sandy beach park',
    '/images/beach/06-img-3963.webp': 'Rocky shoreline with colorful stones and calm water',
    '/images/clouds/01-img-0157.webp': 'A single puffy cloud lit from behind in a deep blue sky',
    '/images/clouds/02-img-0158.webp': 'Clouds and sunburst over a marina',
    '/images/clouds/03-img-0949.jpg': 'Long white cloud over a lake and forested shoreline',
    '/images/clouds/04-img-2028.webp': 'Billowing clouds in a bright blue sky over a road',
    '/images/clouds/05-img-2635.webp': 'Dramatic gray clouds over a lake and hills',
    '/images/clouds/06-img-2742.webp': 'Wispy clouds at sunrise over a lakeside park',
    '/images/clouds/07-img-3606.jpg': 'Towering storm cloud above a street',
    '/images/clouds/08-img-6508.webp': 'Cumulus clouds over calm blue lake water',
    '/images/clouds/09-img-2940.webp': 'Hazy sun behind high clouds over a dock on a lake',
    '/images/clouds/10-img-6875.webp': 'Orange sunset clouds over the water and hills',
    '/images/night/01-dsc1639.jpg': 'Floating paper lanterns on a lake at dusk',
    '/images/night/02-dsc1640.webp': 'Colorful city lights reflected in dark water',
    '/images/night/03-dsc4465-copy.webp': 'Full moon in a black sky',
    '/images/night/04-dsc4587.webp': 'Red and white firework bursting in the night sky',
    '/images/night/05-dsc4645.webp': 'Seattle skyline and Space Needle at night',
    '/images/night/06-dsc4839.webp': 'Colorful out-of-focus string lights at night',
    '/images/night/07-7dc1a670-dd49-49ba-b0e9-31ea505aa642.jpg': 'Pink and green northern lights over trees',
    '/images/night/08-020.webp': 'Colorful light painting swirls at night',
    '/images/night/09-028.webp': 'Two glowing pink and blue light painting shapes',
    '/images/night/10-img-0903.webp': 'Person standing inside a ring of light at night',
    '/images/night/11-img-7168.webp': 'City skyline across the water at night',
    '/images/sunset/01-dsc03907.jpg': 'Silhouette of a person holding up the setting sun over water',
    '/images/sunset/02-dsc03908.webp': 'Sunset seen through beach grass',
    '/images/sunset/03-dsc03920.webp': 'Sun setting on the ocean horizon',
    '/images/sunset/04-dsc03923.webp': 'Orange ocean sunset with people on the beach',
    '/images/sunset/05-dsc04342.webp': 'Two people silhouetted against a beach sunset',
    '/images/sunset/06-dsc04410.webp': 'Birds flying over a golden beach sunset',
    '/images/sunset/07-img-0464.jpg': 'Friends silhouetted on a rock under a colorful sunset sky',
    '/images/sunset/08-img-3579.webp': 'Red and pink clouds at sunset over the ocean',
    '/images/sunset/09-img-0206-1-.webp': 'Sun setting beside a tall sea stack',
    '/images/sunset/10-img-3778.webp': 'Streaky blue and white clouds over a green field',
    '/images/sunset/11-img-7983.webp': 'Tall evergreen trees silhouetted against a pink sunset',
    '/images/sunset/12-img-8030.webp': 'Golden sunset clouds over a riverside trail',
    '/images/sunset/13-img-2657.webp': 'Mount Rainier at sunset above farm fields',
}
