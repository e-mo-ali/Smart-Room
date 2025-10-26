from experta import KnowledgeEngine, Rule
from expert_system.facts import RoomInfo
from expert_system.languages import LANGUAGES

# Interior Design Expert System
class InteriorDesignExpert(KnowledgeEngine):
    def __init__(self):
        super().__init__()
        self.recommendations = []
        self.explanations = []
        self.current_language = 'en'
    
    def set_language(self, lang):
        self.current_language = lang
    
    def add_recommendation(self, category, item, explanation, confidence=0.5):
        self.recommendations.append({
            'category': category,
            'item': item,
            'explanation': explanation,
            'confidence': confidence
        })
        self.explanations.append(explanation)
    
    def get_text(self, key):
        return LANGUAGES.get(self.current_language, LANGUAGES['en']).get(key, key)
    
    # Rules for Living Room
    @Rule(RoomInfo(room_type='living_room', size='small', budget='low', style='modern'))
    def living_room_small_modern_low(self):
        self.add_recommendation('Furniture', 'Compact sectional sofa in neutral colors', 
                              'Small spaces benefit from multifunctional furniture', confidence=0.92)
        self.add_recommendation('Colors', 'Light colors with one accent wall', 
                              'Light colors make small spaces appear larger', confidence=0.80)
        self.add_recommendation('Storage', 'Wall-mounted shelves and ottoman with storage', 
                              'Vertical storage maximizes floor space', confidence=0.88)
    
    @Rule(RoomInfo(room_type='living_room', size='large', budget='high', style='traditional'))
    def living_room_large_traditional_high(self):
        self.add_recommendation('Furniture', 'Chesterfield sofa with matching armchairs', 
                              'Traditional style calls for classic, well-crafted furniture', confidence=0.95)
        self.add_recommendation('Colors', 'Rich burgundy and gold with dark wood accents', 
                              'Traditional palettes use warm, rich colors', confidence=0.85)
        self.add_recommendation('Lighting', 'Crystal chandelier with table lamps', 
                              'Traditional lighting emphasizes elegance', confidence=0.90)
    
    @Rule(RoomInfo(room_type='living_room', size='medium', style='minimalist', color_pref='neutral'))
    def living_room_minimalist_neutral(self):
        self.add_recommendation('Furniture', 'Low-profile sofa with clean lines', 
                              'Minimalist design focuses on simplicity and functionality', confidence=0.90)
        self.add_recommendation('Colors', 'White, beige, and gray palette', 
                              'Neutral colors create a calm, uncluttered appearance', confidence=0.80)
        self.add_recommendation('Decor', 'Few carefully selected art pieces', 
                              'Minimalism emphasizes quality over quantity', confidence=0.85)
    
    @Rule(RoomInfo(room_type='living_room', lifestyle='social', family_size='large'))
    def living_room_social_large_family(self):
        self.add_recommendation('Furniture', 'L-shaped sectional with additional seating', 
                              'Large families need ample seating for gatherings', confidence=0.92)
        self.add_recommendation('Layout', 'Open floor plan with conversation areas', 
                              'Social lifestyles require spaces that encourage interaction', confidence=0.90)
        self.add_recommendation('Storage', 'Built-in entertainment center', 
                              'Organized storage keeps social spaces tidy', confidence=0.88)
    
    @Rule(RoomInfo(room_type='living_room', climate='hot', lighting='natural'))
    def living_room_hot_climate_natural(self):
        self.add_recommendation('Window Treatment', 'Light-filtering blinds or curtains', 
                              'Hot climates require protection from harsh sunlight', confidence=0.95)
        self.add_recommendation('Colors', 'Cool blues and whites', 
                              'Cool colors provide psychological relief', confidence=0.85)
        self.add_recommendation('Materials', 'Natural fibers like cotton and linen', 
                              'Natural materials are comfortable in hot weather', confidence=0.90)
    
    @Rule(RoomInfo(room_type='living_room', size='medium', budget='medium', style='rustic'))
    def living_room_medium_rustic_medium(self):
        self.add_recommendation('Furniture', 'Reclaimed wood coffee table', 
                              'Rustic style highlights natural, rough textures', confidence=0.88)
        self.add_recommendation('Colors', 'Warm earth tones with green accents', 
                              'Earth tones complement rustic themes', confidence=0.80)
        self.add_recommendation('Lighting', 'Lantern-style pendant lights', 
                              'Rustic lighting enhances cozy atmosphere', confidence=0.85)
    
    @Rule(RoomInfo(room_type='living_room', size='large', style='scandinavian', color_pref='bright'))
    def living_room_large_scandinavian_bright(self):
        self.add_recommendation('Furniture', 'Light wood modular sofa', 
                              'Scandinavian style focuses on clean, functional furniture', confidence=0.90)
        self.add_recommendation('Colors', 'Bright whites with pops of yellow', 
                              'Bright colors energize the space', confidence=0.82)
        self.add_recommendation('Decor', 'Minimalist wall art and plants', 
                              'Natural elements bring warmth to Scandinavian rooms', confidence=0.85)
    
    @Rule(RoomInfo(room_type='living_room', family_size='couple', lighting='ambient'))
    def living_room_couple_ambient(self):
        self.add_recommendation('Lighting', 'Dimmer-controlled wall sconces', 
                              'Ambient lighting creates romantic moods', confidence=0.88)
        self.add_recommendation('Furniture', 'Loveseat with plush cushions', 
                              'Seating designed for two encourages intimacy', confidence=0.90)
        self.add_recommendation('Decor', 'Soft throw blankets and candles', 
                              'Soft accessories enhance coziness', confidence=0.85)
    
    @Rule(RoomInfo(room_type='living_room', budget='medium', lifestyle='calm'))
    def living_room_medium_calm(self):
        self.add_recommendation('Colors', 'Soft blues and grays', 
                              'Calm palettes promote relaxation', confidence=0.85)
        self.add_recommendation('Furniture', 'Comfortable recliners', 
                              'Furniture that supports restful activities', confidence=0.88)
        self.add_recommendation('Textures', 'Plush rugs and cushions', 
                              'Soft textures soothe the senses', confidence=0.87)
    
    @Rule(RoomInfo(room_type='living_room', climate='cold', lighting='warm'))
    def living_room_cold_warm_lighting(self):
        self.add_recommendation('Heating', 'Wood-burning fireplace', 
                              'Fireplaces add warmth and ambiance', confidence=0.95)
        self.add_recommendation('Colors', 'Deep reds and burnt orange', 
                              'Warm colors provide psychological heat', confidence=0.85)
        self.add_recommendation('Textiles', 'Heavy drapes and throws', 
                              'Textiles help insulate and add coziness', confidence=0.90)
    
    # Rules for Bedroom
    @Rule(RoomInfo(room_type='bedroom', size='small', functionality='relaxation'))
    def bedroom_small_relaxation(self):
        self.add_recommendation('Furniture', 'Platform bed with built-in storage', 
                              'Small bedrooms need space-efficient furniture', confidence=0.90)
        self.add_recommendation('Colors', 'Soft pastels or earth tones', 
                              'Calming colors promote better sleep', confidence=0.80)
        self.add_recommendation('Lighting', 'Bedside lamps with dimmer switches', 
                              'Adjustable lighting supports relaxation', confidence=0.85)
    
    @Rule(RoomInfo(room_type='bedroom', style='scandinavian', color_pref='neutral'))
    def bedroom_scandinavian_neutral(self):
        self.add_recommendation('Furniture', 'Light wood bed frame with white bedding', 
                              'Scandinavian design emphasizes natural materials', confidence=0.90)
        self.add_recommendation('Colors', 'White with natural wood accents', 
                              'Scandinavian palette focuses on light, airy spaces', confidence=0.80)
        self.add_recommendation('Textiles', 'Cozy throws and natural fiber rugs', 
                              'Hygge concept requires comfortable, natural textiles', confidence=0.85)
    
    @Rule(RoomInfo(room_type='bedroom', family_size='couple', budget='medium'))
    def bedroom_couple_medium_budget(self):
        self.add_recommendation('Furniture', 'Queen-size bed with matching nightstands', 
                              'Couples need adequate space and symmetrical design', confidence=0.88)
        self.add_recommendation('Storage', 'Dresser and walk-in closet organization', 
                              'Couples require sufficient storage for two people', confidence=0.85)
        self.add_recommendation('Seating', 'Comfortable reading chair or bench', 
                              'Additional seating creates a more luxurious feel', confidence=0.80)
    
    @Rule(RoomInfo(room_type='bedroom', lifestyle='active', functionality='work'))
    def bedroom_active_work(self):
        self.add_recommendation('Furniture', 'Adjustable desk with ergonomic chair', 
                              'Active lifestyles often require workspace in bedrooms', confidence=0.90)
        self.add_recommendation('Lighting', 'Task lighting for work area', 
                              'Work functions require proper task lighting', confidence=0.85)
        self.add_recommendation('Organization', 'Wall-mounted organizers and filing', 
                              'Work areas need efficient organization systems', confidence=0.88)
    
    @Rule(RoomInfo(room_type='bedroom', climate='cold', color_pref='warm'))
    def bedroom_cold_climate_warm(self):
        self.add_recommendation('Colors', 'Deep reds, oranges, and browns', 
                              'Warm colors provide psychological warmth', confidence=0.80)
        self.add_recommendation('Textiles', 'Heavy curtains and layered bedding', 
                              'Cold climates require thermal comfort', confidence=0.90)
        self.add_recommendation('Flooring', 'Area rugs or carpet for warmth', 
                              'Soft flooring provides insulation and comfort', confidence=0.85)
    
    @Rule(RoomInfo(room_type='bedroom', size='large', budget='high', style='modern'))
    def bedroom_large_modern_luxury(self):
        self.add_recommendation('Furniture', 'King-size platform bed with integrated nightstands', 
                              'Large modern bedrooms can accommodate substantial furniture', confidence=0.95)
        self.add_recommendation('Features', 'Walk-in closet with custom organization', 
                              'Luxury bedrooms require extensive storage', confidence=0.92)
        self.add_recommendation('Technology', 'Smart lighting and climate control', 
                              'Modern luxury incorporates smart home technology', confidence=0.90)
    
    @Rule(RoomInfo(room_type='bedroom', climate='humid', style='tropical'))
    def bedroom_humid_tropical(self):
        self.add_recommendation('Materials', 'Bamboo and teak furniture', 
                              'Tropical climates suit natural, humidity-resistant materials', confidence=0.92)
        self.add_recommendation('Ventilation', 'Ceiling fans and cross-ventilation', 
                              'Humid climates require excellent air circulation', confidence=0.95)
        self.add_recommendation('Colors', 'Light blues and greens with natural accents', 
                              'Tropical colors evoke coolness and nature', confidence=0.85)
    
    @Rule(RoomInfo(room_type='bedroom', style='bohemian', budget='low'))
    def bedroom_bohemian_low_budget(self):
        self.add_recommendation('Decor', 'Macramé wall hangings', 
                              'Bohemian style values handcrafted decor', confidence=0.85)
        self.add_recommendation('Colors', 'Mixed jewel tones and earth hues', 
                              'Bohemian colors create a vibrant atmosphere', confidence=0.80)
        self.add_recommendation('Furniture', 'Vintage wooden bed frame', 
                              'Secondhand or vintage furniture suits low budgets', confidence=0.75)
    
    @Rule(RoomInfo(room_type='bedroom', size='large', functionality='sleep'))
    def bedroom_large_sleep(self):
        self.add_recommendation('Furniture', 'King-size bed with canopy', 
                              'Large bedrooms can accommodate statement beds', confidence=0.92)
        self.add_recommendation('Colors', 'Neutral tones with soft accents', 
                              'Soft colors create a restful space', confidence=0.80)
        self.add_recommendation('Lighting', 'Blackout curtains and soft bedside lamps', 
                              'Light control supports better sleep', confidence=0.88)
    
    @Rule(RoomInfo(room_type='bedroom', climate='hot', lighting='natural'))
    def bedroom_hot_natural_lighting(self):
        self.add_recommendation('Colors', 'Cool whites and pale blues', 
                              'Cool colors help lower perceived temperature', confidence=0.85)
        self.add_recommendation('Materials', 'Lightweight cotton bedding', 
                              'Breathable fabrics increase comfort in heat', confidence=0.90)
        self.add_rerecommendation('Window Treatment', 'Sheer curtains for privacy and light', 
                              'Light curtains allow airflow and filtered light', confidence=0.92)
    
    @Rule(RoomInfo(room_type='bedroom', lifestyle='active', budget='medium'))
    def bedroom_active_medium_budget(self):
        self.add_recommendation('Furniture', 'Foldable workout bench', 
                              'Active lifestyles benefit from integrated exercise space', confidence=0.85)
        self.add_recommendation('Lighting', 'Bright task lights for workouts', 
                              'Good lighting supports exercise safety', confidence=0.80)
        self.add_recommendation('Storage', 'Compact gym equipment racks', 
                              'Organized storage maximizes space', confidence=0.85)
    
    @Rule(RoomInfo(room_type='bedroom', color_pref='cool'))
    def bedroom_cool_colors(self):
        self.add_recommendation('Colors', 'Shades of blue, green, and lavender', 
                              'Cool colors create calming environments', confidence=0.80)
        self.add_recommendation('Decor', 'Minimal artwork with nature themes', 
                              'Natural imagery complements cool palettes', confidence=0.80)
        self.add_recommendation('Textiles', 'Silk and linen bedding', 
                              'Lightweight materials enhance comfort', confidence=0.85)
    
    # Rules for Kitchen
    @Rule(RoomInfo(room_type='kitchen', size='small', budget='low'))
    def kitchen_small_low_budget(self):
        self.add_recommendation('Storage', 'Open shelving instead of upper cabinets', 
                              'Open shelving is cost-effective and makes spaces feel larger', confidence=0.85)
        self.add_recommendation('Colors', 'Light colors with subway tile backsplash', 
                              'Light colors and classic tiles are budget-friendly', confidence=0.80)
        self.add_recommendation('Appliances', 'Compact, multi-functional appliances', 
                              'Small kitchens need space-efficient appliances', confidence=0.90)
    
    @Rule(RoomInfo(room_type='kitchen', style='modern', budget='high'))
    def kitchen_modern_high_budget(self):
        self.add_recommendation('Countertops', 'Quartz or granite countertops', 
                              'Modern kitchens benefit from high-quality surfaces', confidence=0.95)
        self.add_recommendation('Appliances', 'Stainless steel integrated appliances', 
                              'Modern design emphasizes clean, integrated looks', confidence=0.90)
        self.add_recommendation('Lighting', 'LED strip lights and pendant fixtures', 
                              'Modern lighting focuses on functionality and style', confidence=0.85)
    
    @Rule(RoomInfo(room_type='kitchen', family_size='large', functionality='dining'))
    def kitchen_large_family_dining(self):
        self.add_recommendation('Layout', 'Kitchen island with seating for 4-6', 
                              'Large families need space for casual dining', confidence=0.92)
        self.add_recommendation('Storage', 'Pantry and ample cabinet space', 
                              'Large families require extensive storage', confidence=0.90)
        self.add_recommendation('Appliances', 'Large refrigerator and double oven', 
                              'Large families need high-capacity appliances', confidence=0.95)
    
    @Rule(RoomInfo(room_type='kitchen', style='traditional', color_pref='warm'))
    def kitchen_traditional_warm(self):
        self.add_recommendation('Cabinets', 'Raised panel cabinets in warm wood tones', 
                              'Traditional kitchens feature detailed woodwork', confidence=0.90)
        self.add_recommendation('Hardware', 'Brass or bronze cabinet hardware', 
                              'Traditional hardware complements warm wood tones', confidence=0.85)
        self.add_recommendation('Colors', 'Cream, sage green, or warm beige', 
                              'Traditional palettes use warm, inviting colors', confidence=0.80)
    
    @Rule(RoomInfo(room_type='kitchen', lifestyle='social', functionality='entertainment'))
    def kitchen_social_entertainment(self):
        self.add_recommendation('Layout', 'Open concept with bar seating', 
                              'Social kitchens should connect to living spaces', confidence=0.90)
        self.add_recommendation('Features', 'Wine storage and serving area', 
                              'Entertainment kitchens need serving capabilities', confidence=0.88)
        self.add_recommendation('Lighting', 'Ambient lighting with dimmer controls', 
                              'Entertainment spaces need adjustable lighting', confidence=0.85)
    
    @Rule(RoomInfo(room_type='kitchen', style='farmhouse', color_pref='warm'))
    def kitchen_farmhouse_warm(self):
        self.add_recommendation('Cabinets', 'Shaker-style cabinets in cream or sage', 
                              'Farmhouse style emphasizes simple, functional design', confidence=0.88)
        self.add_recommendation('Countertops', 'Butcher block or marble countertops', 
                              'Farmhouse kitchens use natural materials', confidence=0.90)
        self.add_recommendation('Hardware', 'Oil-rubbed bronze or aged brass', 
                              'Farmhouse hardware has an aged, rustic appearance', confidence=0.85)
    
    @Rule(RoomInfo(room_type='kitchen', functionality='entertaining', budget='high'))
    def kitchen_entertaining_luxury(self):
        self.add_recommendation('Appliances', 'Professional-grade range and wine cooler', 
                              'Entertaining kitchens need high-performance appliances', confidence=0.95)
        self.add_recommendation('Features', 'Large island with prep sink', 
                              'Luxury entertaining requires multiple work stations', confidence=0.92)
        self.add_recommendation('Storage', 'Butler\'s pantry and specialized storage', 
                              'High-end entertaining needs dedicated тайп dedicated service areas', confidence=0.90)
    
    @Rule(RoomInfo(room_type='kitchen', size='medium', style='industrial'))
    def kitchen_medium_industrial(self):
        self.add_recommendation('Materials', 'Exposed brick backsplash', 
                              'Industrial style highlights raw materials', confidence=0.90)
        self.add_recommendation('Lighting', 'Metal pendant lights', 
                              'Industrial lighting features metal and Edison bulbs', confidence=0.85)
        self.add_recommendation('Storage', 'Open metal shelving', 
                              'Open shelving fits industrial aesthetics', confidence=0.88)
    
    @Rule(RoomInfo(room_type='kitchen', family_size='small', budget='low'))
    def kitchen_small_low_budget(self):
        self.add_recommendation('Appliances', 'Compact microwave and toaster oven', 
                              'Small kitchens need space-saving appliances', confidence=0.85)
        self.add_recommendation('Colors', 'Light pastels to brighten space', 
                              'Bright colors make small kitchens feel bigger', confidence=0.80)
        self.add_recommendation('Storage', 'Magnetic spice racks', 
                              'Efficient storage maximizes counter space', confidence=0.85)
    
    @Rule(RoomInfo(room_type='kitchen', functionality='cooking', budget='high'))
    def kitchen_cooking_high_budget(self):
        self.add_recommendation('Appliances', 'Professional-grade gas stove', 
                              'High-end kitchens focus on quality cooking tools', confidence=0.95)
        self.add_recommendation('Countertops', 'Marble or quartz surfaces', 
                              'Durable, luxurious surfaces aid cooking', confidence=0.92)
        self.add_recommendation('Storage', 'Deep drawers with organizers', 
                              'Organized storage improves efficiency', confidence=0.90)
    
    @Rule(RoomInfo(room_type='kitchen', style='minimalist', color_pref='neutral'))
    def kitchen_minimalist_neutral(self):
        self.add_recommendation('Cabinets', 'Flat-panel white cabinetry', 
                              'Minimalist kitchens emphasize simplicity', confidence=0.90)
        self.add_recommendation('Hardware', 'Hidden handles or push-to-open', 
                              'Clean lines enhance minimalism', confidence=0.85)
        self.add_recommendation('Lighting', 'Recessed LED ceiling lights', 
                              'Subtle lighting complements minimalist style', confidence=0.85)
    
    @Rule(RoomInfo(room_type='kitchen', lifestyle='social', size='large'))
    def kitchen_large_social(self):
        self.add_recommendation('Layout', 'Large island with bar stools', 
                              'Islands encourage social gatherings', confidence=0.92)
        self.add_recommendation('Features', 'Built-in wine fridge', 
                              'Social kitchens accommodate entertaining needs', confidence=0.90)
        self.add_recommendation('Lighting', 'Layered lighting with pendants and under-cabinet', 
                              'Lighting zones create ambiance and functionality', confidence=0.88)
    
    # Rules for Bathroom
    @Rule(RoomInfo(room_type='bathroom', size='small', budget='medium'))
    def bathroom_small_medium_budget(self):
        self.add_recommendation('Layout', 'Corner shower to maximize space', 
                              'Small bathrooms benefit from space-efficient layouts', confidence=0.90)
        self.add_recommendation('Storage', 'Recessed medicine cabinet and shelving', 
                              'Built-in storage doesn\'t consume floor space', confidence=0.85)
        self.add_recommendation('Lighting', 'LED mirror lighting', 
                              'Good lighting is essential in small bathrooms', confidence=0.80)
    
    @Rule(RoomInfo(room_type='bathroom', style='modern', color_pref='neutral'))
    def bathroom_modern_neutral(self):
        self.add_recommendation('Fixtures', 'Floating vanity with vessel sink', 
                              'Modern bathrooms feature clean, geometric lines', confidence=0.90)
        self.add_recommendation('Materials', 'Large format tiles in neutral colors', 
                              'Modern design uses minimal grout lines', confidence=0.88)
        self.add_recommendation('Hardware', 'Brushed nickel or matte black fixtures', 
                              'Modern hardware has clean, simple forms', confidence=0.85)
    
    @Rule(RoomInfo(room_type='bathroom', family_size='large', functionality='storage'))
    def bathroom_large_family_storage(self):
        self.add_recommendation('Vanity', 'Double vanity with ample drawer space', 
                              'Large families need multiple users and storage', confidence=0.92)
        self.add_recommendation('Storage', 'Linen closet and built-in niches', 
                              'Families require extensive storage for supplies', confidence=0.90)
        self.add_recommendation('Layout', 'Separate toilet area for privacy', 
                              'Large families benefit from separated functions', confidence=0.88)
    
    @Rule(RoomInfo(room_type='bathroom', climate='humid', lighting='natural'))
    def bathroom_humid_natural(self):
        self.add_recommendation('Ventilation', 'Powerful exhaust fan and window', 
                              'Humid climates require excellent ventilation', confidence=0.95)
        self.add_recommendation('Materials', 'Moisture-resistant materials throughout', 
                              'Humid conditions require special material consideration', confidence=0.92)
        self.add_recommendation('Window Treatment', 'Moisture-resistant blinds', 
                              'Bathroom windows need humidity-resistant treatments', confidence=0.90)
    
    @Rule(RoomInfo(room_type='bathroom', style='spa', functionality='relaxation'))
    def bathroom_spa_relaxation(self):
        self.add_recommendation('Features', 'Soaking tub and rain shower', 
                              'Spa bathrooms prioritize relaxation and luxury', confidence=0.95)
        self.add_recommendation('Materials', 'Natural stone and wood accents', 
                              'Spa design uses natural, calming materials', confidence=0.90)
        self.add_recommendation('Colors', 'Neutral earth tones', 
                              'Spa environments use calming, natural colors', confidence=0.85)
    
    @Rule(RoomInfo(room_type='bathroom', budget='low', size='small'))
    def bathroom_budget_small(self):
        self.add_recommendation('Upgrades', 'New paint, fixtures, and mirror', 
                              'Small budget improvements focus on visible changes', confidence=0.80)
        self.add_recommendation('Storage', 'Over-toilet storage and shower caddies', 
                              'Budget storage uses available space efficiently', confidence=0.85)
        self.add_recommendation('Lighting', 'LED bulbs and simple fixtures', 
                              'Budget lighting focuses on energy efficiency', confidence=0.80)
    
    @Rule(RoomInfo(room_type='bathroom', size='medium', style='modern'))
    def bathroom_medium_modern(self):
        self.add_recommendation('Fixtures', 'Wall-mounted faucets', 
                              'Modern bathrooms emphasize sleek hardware', confidence=0.90)
        self.add_recommendation('Storage', 'Floating vanities', 
                              'Floating vanities create open floor space', confidence=0.88)
        self.add_recommendation('Colors', 'Monochrome palette', 
                              'Simple palettes complement modern design', confidence=0.85)
    
    @Rule(RoomInfo(room_type='bathroom', climate='dry'))
    def bathroom_dry_climate(self):
        self.add_recommendation('Materials', 'Moisture-resistant tiles', 
                              'Dry climates still need durable surfaces', confidence=0.85)
        self.add_recommendation('Lighting', 'Bright task lights for grooming', 
                              'Good lighting supports bathroom tasks', confidence=0.80)
        self.add_recommendation('Ventilation', 'Ceiling exhaust fan', 
                              'Proper ventilation prevents dust buildup', confidence=0.90)
    
    @Rule(RoomInfo(room_type='bathroom', functionality='relaxation'))
    def bathroom_relaxation(self):
        self.add_recommendation('Features', 'Freestanding soaking tub', 
                              'Relaxing bathrooms focus on luxury', confidence=0.92)
        self.add_recommendation('Lighting', 'Dimmer-controlled wall sconces', 
                              'Soft lighting enhances relaxation', confidence=0.85)
        self.add_recommendation('Decor', 'Scented candles and plants', 
                              'Accessories complete the spa-like atmosphere', confidence=0.80)
    
    @Rule(RoomInfo(room_type='bathroom', budget='medium'))
    def bathroom_medium_budget(self):
        self.add_recommendation('Upgrades', 'New faucets and showerheads', 
                              'Medium budget focuses on impactful updates', confidence=0.80)
        self.add_recommendation('Storage', 'Shelving over toilet', 
                              'Smart storage uses unused space', confidence=0.85)
        self.add_recommendation('Colors', 'Neutral tones with accent tiles', 
                              'Subtle color adds interest', confidence=0.80)
    
    @Rule(RoomInfo(room_type='bathroom', size='small', lighting='natural'))
    def bathroom_small_natural_lighting(self):
        self.add_recommendation('Window Treatment', 'Frosted glass or shades', 
                              'Privacy with natural light', confidence=0.90)
        self.add_recommendation('Colors', 'White or pale pastels', 
                              'Light colors enlarge space perception', confidence=0.85)
        self.add_recommendation('Storage', 'Wall-mounted baskets', 
                              'Vertical storage saves space', confidence=0.88)
    
    # Rules for Dining Room
    @Rule(RoomInfo(room_type='dining_room', size='large', style='traditional'))
    def dining_room_large_traditional(self):
        self.add_recommendation('Furniture', 'Formal dining table for 8-10 people', 
                              'Large traditional dining rooms accommodate formal entertaining', confidence=0.95)
        self.add_recommendation('Lighting', 'Statement chandelier over table', 
                              'Traditional dining rooms feature dramatic lighting', confidence=0.90)
        self.add_recommendation('Storage', 'China cabinet or buffet', 
                              'Formal dining requires storage for serving pieces', confidence=0.88)
    
    @Rule(RoomInfo(room_type='dining_room', family_size='small', style='modern'))
    def dining_room_small_modern(self):
        self.add_recommendation('Furniture', 'Round table for 4 with modern chairs', 
                              'Small families need compact, efficient dining', confidence=0.90)
        self.add_recommendation('Lighting', 'Pendant lights or track lighting', 
                              'Modern dining rooms use contemporary lighting', confidence=0.85)
        self.add_recommendation('Colors', 'Monochromatic scheme with accent colors', 
                              'Modern design often uses simple color schemes', confidence=0.80)
    
    @Rule(RoomInfo(room_type='dining_room', lifestyle='social', functionality='entertainment'))
    def dining_room_social_entertainment(self):
        self.add_recommendation('Furniture', 'Expandable table with extra seating', 
                              'Social dining requires flexibility for gatherings', confidence=0.90)
        self.add_recommendation('Layout', 'Open to kitchen for easy serving', 
                              'Entertainment dining benefits from kitchen connection', confidence=0.88)
        self.add_recommendation('Features', 'Bar cart or serving station', 
                              'Social dining needs serving and beverage areas', confidence=0.85)
    
    @Rule(RoomInfo(room_type='dining_room', style='eclectic', color_pref='bright'))
    def dining_room_eclectic_bright(self):
        self.add_recommendation('Furniture', 'Mix of different chair styles', 
                              'Eclectic style celebrates variety and personality', confidence=0.85)
        self.add_recommendation('Colors', 'Bold accent wall with colorful accessories', 
                              'Eclectic design allows for creative color use', confidence=0.80)
        self.add_recommendation('Lighting', 'Statement chandelier or pendant cluster', 
                              'Eclectic lighting can be dramatic and unique', confidence=0.88)
    
    @Rule(RoomInfo(room_type='dining_room', climate='cold', lighting='warm'))
    def dining_room_cold_warm_lighting(self):
        self.add_recommendation('Lighting', 'Warm-toned bulbs and candles', 
                              'Cold climates benefit from warm, cozy lighting', confidence=0.90)
        self.add_recommendation('Textiles', 'Heavy curtains and table runners', 
                              'Cold climates need textile warmth', confidence=0.85)
        self.add_recommendation('Colors', 'Rich reds and golds', 
                              'Warm colors provide psychological comfort', confidence=0.80)
    
    @Rule(RoomInfo(room_type='dining_room', budget='low', color_pref='warm'))
    def dining_room_low_budget_warm_colors(self):
        self.add_recommendation('Colors', 'Warm neutrals like beige and taupe', 
                              'Warm colors create inviting atmosphere', confidence=0.80)
        self.add_recommendation('Furniture', 'Secondhand wooden table', 
                              'Budget-friendly with character', confidence=0.75)
        self.add_recommendation('Lighting', 'Simple pendant lamp', 
                              'Affordable but effective lighting', confidence=0.80)
    
    @Rule(RoomInfo(room_type='dining_room', lifestyle='formal'))
    def dining_room_formal(self):
        self.add_recommendation('Furniture', 'Large polished wood table', 
                              'Formal dining requires substantial furniture', confidence=0.95)
        self.add_recommendation('Decor', 'Elegant table settings and china cabinet', 
                              'Accentuate formality with decor', confidence=0.90)
        self.add_recommendation('Lighting', 'Chandeliers and sconces', 
                              'Dramatic lighting completes the look', confidence=0.90)
    
    @Rule(RoomInfo(room_type='dining_room', climate='hot', size='small'))
    def dining_room_hot_small(self):
        self.add_recommendation('Colors', 'Light, cool colors', 
                              'Keep it fresh in warm climates', confidence=0.85)
        self.add_recommendation('Furniture', 'Glass top table with metal chairs', 
                              'Materials stay cool and are easy to clean', confidence=0.88)
        self.add_recommendation('Lighting', 'Ceiling fan with light', 
                              'Combine airflow and illumination', confidence=0.90)
    
    @Rule(RoomInfo(room_type='dining_room', color_pref='bright'))
    def dining_room_bright_colors(self):
        self.add_recommendation('Colors', 'Bold accent walls', 
                              'Bright colors energize the space', confidence=0.80)
        self.add_recommendation('Furniture', 'Simple neutral chairs', 
                              'Balance bright walls with simple furniture', confidence=0.85)
        self.add_recommendation('Decor', 'Colorful art pieces', 
                              'Accentuate with artwork', confidence=0.80)
    
    # Rules for Home Office
    @Rule(RoomInfo(room_type='office', functionality='work', size='small'))
    def office_work_small(self):
        self.add_recommendation('Furniture', 'Compact desk with vertical storage', 
                              'Small offices need space-efficient work surfaces', confidence=0.90)
        self.add_recommendation('Lighting', 'Task lighting and natural light', 
                              'Work spaces require excellent lighting', confidence=0.85)
        self.add_recommendation('Organization', 'Wall-mounted organizers and filing', 
                              'Small offices need vertical organization', confidence=0.88)
    
    @Rule(RoomInfo(room_type='office', style='modern', budget='high'))
    def office_modern_high_budget(self):
        self.add_recommendation('Furniture', 'Executive desk with ergonomic chair', 
                              'Modern offices emphasize comfort and functionality', confidence=0.95)
        self.add_recommendation('Technology', 'Built-in cable management and charging', 
                              'Modern offices need integrated technology solutions', confidence=0.90)
        self.add_recommendation('Materials', 'Glass and metal with wood accents', 
                              'Modern offices use contemporary materials', confidence=0.88)
    
    @Rule(RoomInfo(room_type='office', lifestyle='active', functionality='work'))
    def office_active_work(self):
        self.add_recommendation('Furniture', 'Standing desk with adjustable height', 
                              'Active lifestyles benefit from movement options', confidence=0.90)
        self.add_recommendation('Seating', 'Exercise ball or active seating options', 
                              'Active workers need dynamic seating', confidence=0.85)
        self.add_recommendation('Layout', 'Space for stretching or brief exercise', 
                              'Active workers need space for movement', confidence=0.85)
    
    @Rule(RoomInfo(room_type='office', family_size='couple', functionality='work'))
    def office_couple_shared_work(self):
        self.add_recommendation('Layout', 'Two work stations with shared storage', 
                              'Couples need individual work spaces', confidence=0.90)
        self.add_recommendation('Furniture', 'L-shaped desk configuration', 
                              'Shared offices benefit from efficient layouts', confidence=0.88)
        self.add_recommendation('Technology', 'Multiple outlets and cable management', 
                              'Shared offices need extensive technology support', confidence=0.85)
    
    @Rule(RoomInfo(room_type='office', style='traditional', budget='high'))
    def office_traditional_luxury(self):
        self.add_recommendation('Furniture', 'Mahogany desk with leather chair', 
                              'Traditional luxury offices use rich materials', confidence=0.95)
        self.add_recommendation('Storage', 'Built-in bookcases and filing cabinets', 
                              'Traditional offices feature extensive built-ins', confidence=0.90)
        self.add_recommendation('Decor', 'Persian rug and classic artwork', 
                              'Traditional offices include refined accessories', confidence=0.88)
    
    @Rule(RoomInfo(room_type='office', size='medium', style='contemporary'))
    def office_medium_contemporary(self):
        self.add_recommendation('Furniture', 'Ergonomic office chair and desk', 
                              'Comfort and function are key', confidence=0.90)
        self.add_recommendation('Lighting', 'Adjustable desk lamp', 
                              'Task lighting improves productivity', confidence=0.85)
        self.add_recommendation('Storage', 'Modular shelving units', 
                              'Flexible storage adapts to needs', confidence=0.88)
    
    @Rule(RoomInfo(room_type='office', budget='low', lifestyle='calm'))
    def office_low_budget_calm(self):
        self.add_recommendation('Colors', 'Soft greens and blues', 
                              'Calming colors reduce stress', confidence=0.80)
        self.add_recommendation('Furniture', 'Simple desk with storage', 
                              'Affordable and practical', confidence=0.85)
        self.add_recommendation('Decor', 'Plants and natural light', 
                              'Natural elements boost mood', confidence=0.80)
    
    @Rule(RoomInfo(room_type='office', climate='cold', lighting='warm'))
    def office_cold_warm_lighting(self):
        self.add_recommendation('Heating', 'Space heater for warmth', 
                              'Keep the workspace comfortable', confidence=0.90)
        self.add_recommendation('Lighting', 'Warm LED bulbs', 
                              'Warm light counters cold environment', confidence=0.85)
        self.add_recommendation('Furniture', 'Cozy chair with throw blanket', 
                              'Comfort improves focus', confidence=0.85)
    
    @Rule(RoomInfo(room_type='office', functionality='creative'))
    def office_creative(self):
        self.add_recommendation('Colors', 'Bright and inspiring colors', 
                              'Stimulate creativity with vibrant colors', confidence=0.80)
        self.add_recommendation('Storage', 'Open shelves with supplies', 
                              'Easy access to materials encourages creativity', confidence=0.85)
        self.add_recommendation('Lighting', 'Natural light with adjustable blinds', 
                              'Adapt light for mood and work', confidence=0.88)
    
    @Rule(RoomInfo(room_type='office', lifestyle='private'))
    def office_private(self):
        self.add_recommendation('Layout', 'Partition screens', 
                              'Create private work zones', confidence=0.90)
        self.add_recommendation('Soundproofing', 'Acoustic panels', 
                              'Reduce distractions for privacy', confidence=0.85)
        self.add_recommendation('Lighting', 'Soft ambient lighting', 
                              'Private offices benefit from gentle light', confidence=0.80)
    
    # General style rules
    @Rule(RoomInfo(style='industrial'))
    def industrial_style(self):
        self.add_recommendation('Materials', 'Exposed brick, metal, and concrete', 
                              'Industrial style celebrates raw materials', confidence=0.90)
        self.add_recommendation('Colors', 'Neutral palette with metal accents', 
                              'Industrial design uses muted, urban colors', confidence=0.80)
        self.add_recommendation('Lighting', 'Edison bulbs and metal fixtures', 
                              'Industrial lighting emphasizes function and history', confidence=0.85)
    
    @Rule(RoomInfo(style='bohemian'))
    def bohemian_style(self):
        self.add_recommendation('Colors', 'Rich jewel tones and warm colors', 
                              'Bohemian style embraces vibrant, eclectic colors', confidence=0.80)
        self.add_recommendation('Textiles', 'Layered rugs, tapestries, and cushions', 
                              'Bohemian design celebrates textile arts', confidence=0.85)
        self.add_recommendation('Decor', 'Global artifacts and handmade items', 
                              'Bohemian style values artisanal and travel-inspired pieces', confidence=0.88)
    
    # Budget-specific rules
    @Rule(RoomInfo(budget='low'))
    def low_budget_general(self):
        self.add_recommendation('Strategy', 'DIY projects and thrift store finds', 
                              'Low budgets benefit from creativity', confidence=0.70)
        self.add_recommendation('Priorities', 'Focus on paint and lighting changes', 
                              'Paint and lighting provide maximum impact', confidence=0.75)
        self.add_recommendation('Shopping', 'Buy versatile pieces that work in multiple rooms', 
                              'Versatile pieces provide better value', confidence=0.70)
    
    @Rule(RoomInfo(budget='high'))
    def high_budget_general(self):
        self.add_recommendation('Strategy', 'Invest in quality, timeless pieces', 
                              'High budgets allow for long-term investment pieces', confidence=0.90)
        self.add_recommendation('Priorities', 'Custom built-ins and high-end finishes', 
                              'Custom work provides unique, perfectly fitted solutions', confidence=0.92)
        self.add_recommendation('Shopping', 'Work with professional designers', 
                              'Professional help ensures optimal use of budget', confidence=0.88)
    
    # Climate-specific rules
    @Rule(RoomInfo(climate='hot'))
    def hot_climate_general(self):
        self.add_recommendation('Materials', 'Light, breathable fabrics and surfaces', 
                              'Hot climates require materials that don\'t retain heat', confidence=0.92)
        self.add_recommendation('Colors', 'Light, reflective colors', 
                              'Light colors reflect heat and feel cooler', confidence=0.85)
        self.add_recommendation('Ventilation', 'Ceiling fans and cross-ventilation', 
                              'Hot climates need excellent air circulation', confidence=0.95)
    
    @Rule(RoomInfo(climate='cold'))
    def cold_climate_general(self):
        self.add_recommendation('Materials', 'Heavy fabrics and insulating materials', 
                              'Cold climates benefit from thermal mass and insulation', confidence=0.90)
        self.add_recommendation('Colors', 'Warm, rich colors', 
                              'Warm colors provide psychological comfort', confidence=0.85)
        self.add_recommendation('Lighting', 'Warm lighting to counter short days', 
                              'Warm lighting compensates for limited natural light', confidence=0.88)
    
    # Additional functional rules
    @Rule(RoomInfo(functionality='storage'))
    def storage_functionality(self):
        self.add_recommendation('Solutions', 'Built-in storage and multi-functional furniture', 
                              'Storage needs require creative and integrated solutions', confidence=0.90)
        self.add_recommendation('Organization', 'Categorized storage with clear labeling', 
                              'Good storage requires systematic organization', confidence=0.88)
        self.add_recommendation('Access', 'Frequently used items at convenient heights', 
                              'Storage should be organized by frequency of use', confidence=0.85)
    
    @Rule(RoomInfo(lighting='natural'))
    def natural_lighting_preference(self):
        self.add_recommendation('Windows', 'Maximize natural light with appropriate treatments', 
                              'Natural light preference requires optimized window design', confidence=0.92)
        self.add_recommendation('Mirrors', 'Strategic mirror placement to reflect light', 
                              'Mirrors can amplify and distribute natural light', confidence=0.88)
        self.add_recommendation('Colors', 'Light colors that reflect natural light', 
                              'Light colors enhance natural light distribution', confidence=0.85)
    
    @Rule(RoomInfo(color_pref='bright'))
    def bright_color_preference(self):
        self.add_recommendation('Strategy', 'Use bright colors as accents, not dominants', 
                              'Bright colors work best in controlled amounts', confidence=0.80)
        self.add_recommendation('Balance', 'Pair bright colors with neutral backgrounds', 
                              'Neutral backgrounds prevent bright colors from overwhelming', confidence=0.85)
        self.add_recommendation('Lighting', 'Ensure adequate lighting to support bright colors', 
                              'Bright colors need good lighting to appear vibrant', confidence=0.80)
    
    @Rule(RoomInfo(lifestyle='calm'))
    def calm_lifestyle(self):
        self.add_recommendation('Colors', 'Soft, muted colors that promote tranquility', 
                              'Calm lifestyles benefit from peaceful color schemes', confidence=0.85)
        self.add_recommendation('Clutter', 'Minimize visual clutter and distractions', 
                              'Calm environments require organized, uncluttered spaces', confidence=0.90)
        self.add_recommendation('Textures', 'Soft, natural textures', 
                              'Tactile comfort supports calm lifestyles', confidence=0.88)
    
    @Rule(RoomInfo(lifestyle='private'))
    def private_lifestyle(self):
        self.add_recommendation('Layout', 'Create intimate, enclosed spaces', 
                              'Private lifestyles prefer separated, cozy areas', confidence=0.90)
        self.add_recommendation('Window Treatment', 'Privacy-focused window treatments', 
                              'Private lifestyles require good privacy control', confidence=0.85)
        self.add_recommendation('Lighting', 'Soft, ambient lighting for intimacy', 
                              'Private spaces benefit from gentle, warm lighting', confidence=0.80)
    
    # Size-specific rules
    @Rule(RoomInfo(size='large'))
    def large_room_general(self):
        self.add_recommendation('Layout', 'Create multiple functional zones', 
                              'Large rooms can accommodate multiple activities', confidence=0.92)
        self.add_recommendation('Scale', 'Use appropriately scaled furniture', 
                              'Large rooms need substantial furniture to avoid looking empty', confidence=0.90)
        self.add_recommendation('Lighting', 'Layer lighting for different zones', 
                              'Large rooms require multiple light sources', confidence=0.88)
    
    @Rule(RoomInfo(size='small'))
    def small_room_general(self):
        self.add_recommendation('Strategy', 'Maximize vertical space and natural light', 
                              'Small rooms benefit from height and light', confidence=0.90)
        self.add_recommendation('Furniture', 'Choose multi-functional pieces', 
                              'Small rooms require furniture that serves multiple purposes', confidence=0.88)
        self.add_recommendation('Mirrors', 'Use mirrors to create illusion of space', 
                              'Mirrors can make small rooms appear larger', confidence=0.85)
    
    # Additional living room rules
    @Rule(RoomInfo(room_type='living_room', style='mid_century', color_pref='warm'))
    def living_room_mid_century_warm(self):
        self.add_recommendation('Furniture', 'Teak furniture with clean lines', 
                              'Mid-century modern emphasizes natural wood and geometry', confidence=0.90)
        self.add_recommendation('Colors', 'Orange, brown, and avocado accents', 
                              'Mid-century palettes include bold, retro colors', confidence=0.80)
        self.add_recommendation('Lighting', 'Starburst chandeliers and arc lamps', 
                              'Mid-century lighting features dramatic, sculptural forms', confidence=0.88)
    
    @Rule(RoomInfo(room_type='living_room', family_size='single', lifestyle='minimalist'))
    def living_room_single_minimalist(self):
        self.add_recommendation('Furniture', 'Simple loveseat and one accent chair', 
                              'Single occupancy needs minimal seating', confidence=0.85)
        self.add_recommendation('Storage', 'Hidden storage to maintain clean lines', 
                              'Minimalist design requires concealed storage', confidence=0.88)
        self.add_recommendation('Decor', 'One or two statement pieces only', 
                              'Minimalism focuses on essential items', confidence=0.80)
    
    # Seasonal and special considerations
    @Rule(RoomInfo(lighting='task', functionality='work'))
    def task_lighting_work(self):
        self.add_recommendation('Lighting', 'Adjustable desk lamps and under-cabinet lighting', 
                              'Task work requires focused, adjustable lighting', confidence=0.90)
        self.add_recommendation('Placement', 'Lighting from multiple angles to reduce shadows', 
                              'Good task lighting eliminates eye strain', confidence=0.85)
        self.add_recommendation('Quality', 'High-quality LED bulbs for consistent light', 
                              'Task lighting requires reliable, consistent illumination', confidence=0.88)
    
    @Rule(RoomInfo(color_pref='cool', climate='hot'))
    def cool_colors_hot_climate(self):
        self.add_recommendation('Colors', 'Blues, greens, and cool grays', 
                              'Cool colors provide psychological relief in hot climates', confidence=0.85)
        self.add_recommendation('Intensity', 'Use lighter tints of cool colors', 
                              'Light cool colors are most effective in hot climates', confidence=0.80)
        self.add_recommendation('Accents', 'White or very light accents', 
                              'Light accents enhance the cooling effect', confidence=0.80)
    
    # Multi-functional space rules
    @Rule(RoomInfo(functionality='entertainment', family_size='large'))
    def entertainment_large_family(self):
        self.add_recommendation('Seating', 'Sectional seating with ottomans', 
                              'Large families need flexible seating arrangements', confidence=0.92)
        self.add_recommendation('Storage', 'Entertainment center with game storage', 
                              'Family entertainment requires organized storage', confidence=0.90)
        self.add_recommendation('Layout', 'Multiple conversation areas', 
                              'Large families benefit from varied social spaces', confidence=0.88)
    
    @Rule(RoomInfo(size='medium', budget='medium', style='contemporary'))
    def medium_room_contemporary(self):
        self.add_recommendation('Furniture', 'Streamlined furniture with clean lines', 
                              'Contemporary style emphasizes simplicity and function', confidence=0.90)
        self.add_recommendation('Materials', 'Mix of metal, glass, and wood', 
                              'Contemporary design uses modern materials', confidence=0.88)
        self.add_recommendation('Colors', 'Monochromatic with bold accent colors', 
                              'Contemporary palettes are sophisticated and controlled', confidence=0.85)
    # Living Room new rules
    @Rule(RoomInfo(room_type='living_room', size='medium', budget='medium', style='rustic'))
    def living_room_medium_rustic_medium(self):
        self.add_recommendation('Furniture', 'Reclaimed wood coffee table', 
                                'Rustic style highlights natural, rough textures', confidence=0.55)
        self.add_recommendation('Colors', 'Warm earth tones with green accents', 
                                'Earth tones complement rustic themes', confidence=0.75)
        self.add_recommendation('Lighting', 'Lantern-style pendant lights', 
                                'Rustic lighting enhances cozy atmosphere', confidence=0.80)

    @Rule(RoomInfo(room_type='living_room', size='large', style='scandinavian', color_pref='bright'))
    def living_room_large_scandinavian_bright(self):
        self.add_recommendation('Furniture', 'Light wood modular sofa', 
                                'Scandinavian style focuses on clean, functional furniture', confidence=0.55)
        self.add_recommendation('Colors', 'Bright whites with pops of yellow', 
                                'Bright colors energize the space', confidence=0.75)
        self.add_recommendation('Decor', 'Minimalist wall art and plants', 
                                'Natural elements bring warmth to Scandinavian rooms', confidence=0.80)

    @Rule(RoomInfo(room_type='living_room', family_size='couple', lighting='ambient'))
    def living_room_couple_ambient(self):
        self.add_recommendation('Lighting', 'Dimmer-controlled wall sconces', 
                                'Ambient lighting creates romantic moods', confidence=0.88)
        self.add_recommendation('Furniture', 'Loveseat with plush cushions', 
                                'Seating designed for two encourages intimacy', confidence=0.43)
        self.add_recommendation('Decor', 'Soft throw blankets and candles', 
                                'Soft accessories enhance coziness', confidence=0.84)

    @Rule(RoomInfo(room_type='living_room', budget='medium', lifestyle='calm'))
    def living_room_medium_calm(self):
        self.add_recommendation('Colors', 'Soft blues and grays', 
                                'Calm palettes promote relaxation', confidence=0.88)
        self.add_recommendation('Furniture', 'Comfortable recliners', 
                                'Furniture that supports restful activities', confidence=0.43)
        self.add_recommendation('Textures', 'Plush rugs and cushions', 
                                'Soft textures soothe the senses', confidence=0.84)

    @Rule(RoomInfo(room_type='living_room', climate='cold', lighting='warm'))
    def living_room_cold_warm_lighting(self):
        self.add_recommendation('Heating', 'Wood-burning fireplace', 
                                'Fireplaces add warmth and ambiance', confidence=0.88)
        self.add_recommendation('Colors', 'Deep reds and burnt orange', 
                                'Warm colors provide psychological heat', confidence=0.43)
        self.add_recommendation('Textiles', 'Heavy drapes and throws', 
                                'Textiles help insulate and add coziness', confidence=0.84)

    # Bedroom new rules
    @Rule(RoomInfo(room_type='bedroom', style='bohemian', budget='low'))
    def bedroom_bohemian_low_budget(self):
        self.add_recommendation('Decor', 'Macramé wall hangings', 
                                'Bohemian style values handcrafted decor', confidence=0.77)
        self.add_recommendation('Colors', 'Mixed jewel tones and earth hues', 
                                'Bohemian colors create a vibrant atmosphere', confidence=0.68)
        self.add_recommendation('Furniture', 'Vintage wooden bed frame', 
                                'Secondhand or vintage furniture suits low budgets', confidence=0.78)

    @Rule(RoomInfo(room_type='bedroom', size='large', functionality='sleep'))
    def bedroom_large_sleep(self):
        self.add_recommendation('Furniture', 'King-size bed with canopy', 
                                'Large bedrooms can accommodate statement beds', confidence=0.37)
        self.add_recommendation('Colors', 'Neutral tones with soft accents', 
                                'Soft colors create a restful space', confidence=0.879)
        self.add_recommendation('Lighting', 'Blackout curtains and soft bedside lamps', 
                                'Light control supports better sleep', confidence=0.675)

    @Rule(RoomInfo(room_type='bedroom', climate='hot', lighting='natural'))
    def bedroom_hot_natural_lighting(self):
        self.add_recommendation('Colors', 'Cool whites and pale blues', 
                                'Cool colors help lower perceived temperature', confidence=0.54)
        self.add_recommendation('Materials', 'Lightweight cotton bedding', 
                                'Breathable fabrics increase comfort in heat', confidence=0.87)
        self.add_recommendation('Window Treatment', 'Sheer curtains for privacy and light', 
                                'Light curtains allow airflow and filtered light', confidence=0.87)

    @Rule(RoomInfo(room_type='bedroom', lifestyle='active', budget='medium'))
    def bedroom_active_medium_budget(self):
        self.add_recommendation('Furniture', 'Foldable workout bench', 
                                'Active lifestyles benefit from integrated exercise space', confidence=0.89)
        self.add_recommendation('Lighting', 'Bright task lights for workouts', 
                                'Good lighting supports exercise safety', confidence=0.46)
        self.add_recommendation('Storage', 'Compact gym equipment racks', 
                                'Organized storage maximizes space', confidence=0.67)

    @Rule(RoomInfo(room_type='bedroom', color_pref='cool'))
    def bedroom_cool_colors(self):
        self.add_recommendation('Colors', 'Shades of blue, green, and lavender', 
                                'Cool colors create calming environments', confidence=0.34)
        self.add_recommendation('Decor', 'Minimal artwork with nature themes', 
                                'Natural imagery complements cool palettes', confidence=0.43)
        self.add_recommendation('Textiles', 'Silk and linen bedding', 
                                'Lightweight materials enhance comfort', confidence=0.43)

    # Kitchen new rules 
    @Rule(RoomInfo(room_type='kitchen', size='medium', style='industrial'))
    def kitchen_medium_industrial(self):
        self.add_recommendation('Materials', 'Exposed brick backsplash', 
                                'Industrial style highlights raw materials', confidence=0.879)
        self.add_recommendation('Lighting', 'Metal pendant lights', 
                                'Industrial lighting features metal and Edison bulbs', confidence=0.76)
        self.add_recommendation('Storage', 'Open metal shelving', 
                                'Open shelving fits industrial aesthetics', confidence=0.187)

    @Rule(RoomInfo(room_type='kitchen', family_size='small', budget='low'))
    def kitchen_small_low_budget(self):
        self.add_recommendation('Appliances', 'Compact microwave and toaster oven', 
                                'Small kitchens need space-saving appliances', confidence=0.69)
        self.add_recommendation('Colors', 'Light pastels to brighten space', 
                                'Bright colors make small kitchens feel bigger', confidence=0.76)
        self.add_recommendation('Storage', 'Magnetic spice racks', 
                                'Efficient storage maximizes counter space', confidence=0.67)

    @Rule(RoomInfo(room_type='kitchen', functionality='cooking', budget='high'))
    def kitchen_cooking_high_budget(self):
        self.add_recommendation('Appliances', 'Professional-grade gas stove', 
                                'High-end kitchens focus on quality cooking tools', confidence=0.78)
        self.add_recommendation('Countertops', 'Marble or quartz surfaces', 
                                'Durable, luxurious surfaces aid cooking', confidence=0.87)
        self.add_recommendation('Storage', 'Deep drawers with organizers', 
                                'Organized storage improves efficiency', confidence=0.34)

    @Rule(RoomInfo(room_type='kitchen', style='minimalist', color_pref='neutral'))
    def kitchen_minimalist_neutral(self):
        self.add_recommendation('Cabinets', 'Flat-panel white cabinetry', 
                                'Minimalist kitchens emphasize simplicity', confidence=0.63)
        self.add_recommendation('Hardware', 'Hidden handles or push-to-open', 
                                'Clean lines enhance minimalism', confidence=0.546)
        self.add_recommendation('Lighting', 'Recessed LED ceiling lights', 
                                'Subtle lighting complements minimalist style', confidence=0.564)

    @Rule(RoomInfo(room_type='kitchen', lifestyle='social', size='large'))
    def kitchen_large_social(self):
        self.add_recommendation('Layout', 'Large island with bar stools', 
                                'Islands encourage social gatherings', confidence=0.75)
        self.add_recommendation('Features', 'Built-in wine fridge', 
                                'Social kitchens accommodate entertaining needs', confidence=0.45)
        self.add_recommendation('Lighting', 'Layered lighting with pendants and under-cabinet', 
                                'Lighting zones create ambiance and functionality', confidence=0.67)

    # Bathroom new rules
    @Rule(RoomInfo(room_type='bathroom', size='medium', style='modern'))
    def bathroom_medium_modern(self):
        self.add_recommendation('Fixtures', 'Wall-mounted faucets', 
                                'Modern bathrooms emphasize sleek hardware', confidence=0.983)
        self.add_recommendation('Storage', 'Floating vanities', 
                                'Floating vanities create open floor space', confidence=0.38)
        self.add_recommendation('Colors', 'Monochrome palette', 
                                'Simple palettes complement modern design', confidence=0.287)

    @Rule(RoomInfo(room_type='bathroom', climate='dry'))
    def bathroom_dry_climate(self):
        self.add_recommendation('Materials', 'Moisture-resistant tiles', 
                                'Dry climates still need durable surfaces', confidence=0.8792)
        self.add_recommendation('Lighting', 'Bright task lights for grooming', 
                                'Good lighting supports bathroom tasks', confidence=0.671)
        self.add_recommendation('Ventilation', 'Ceiling exhaust fan', 
                                'Proper ventilation prevents dust buildup', confidence=0.52)

    @Rule(RoomInfo(room_type='bathroom', functionality='relaxation'))
    def bathroom_relaxation(self):
        self.add_recommendation('Features', 'Freestanding soaking tub', 
                                'Relaxing bathrooms focus on luxury', confidence=0.67)
        self.add_recommendation('Lighting', 'Dimmer-controlled wall sconces', 
                                'Soft lighting enhances relaxation', confidence=0.35)
        self.add_recommendation('Decor', 'Scented candles and plants', 
                                'Accessories complete the spa-like atmosphere', confidence=0.34)

    @Rule(RoomInfo(room_type='bathroom', budget='medium'))
    def bathroom_medium_budget(self):
        self.add_recommendation('Upgrades', 'New faucets and showerheads', 
                                'Medium budget focuses on impactful updates', confidence=0.54)
        self.add_recommendation('Storage', 'Shelving over toilet', 
                                'Smart storage uses unused space', confidence=0.54)
        self.add_recommendation('Colors', 'Neutral tones with accent tiles', 
                                'Subtle color adds interest', confidence=0.76)

    @Rule(RoomInfo(room_type='bathroom', size='small', lighting='natural'))
    def bathroom_small_natural_lighting(self):
        self.add_recommendation('Window Treatment', 'Frosted glass or shades', 
                                'Privacy with natural light', confidence=0.76)
        self.add_recommendation('Colors', 'White or pale pastels', 
                                'Light colors enlarge space perception', confidence=0.56)
        self.add_recommendation('Storage', 'Wall-mounted baskets', 
                                'Vertical storage saves space', confidence=0.65)

    # Dining Room new rules
    @Rule(RoomInfo(room_type='dining_room', size='medium', style='modern'))
    def dining_room_medium_modern(self):
        self.add_recommendation('Furniture', 'Rectangular dining table with sleek chairs', 
                                'Modern dining emphasizes clean shapes', confidence=0.54)
        self.add_recommendation('Lighting', 'Track lighting over table', 
                                'Focused lighting enhances meals', confidence=0.54)
        self.add_recommendation('Decor', 'Minimal centerpiece', 
                                'Keep it simple to avoid clutter', confidence=0.09)

    @Rule(RoomInfo(room_type='dining_room', budget='low', color_pref='warm'))
    def dining_room_low_budget_warm_colors(self):
        self.add_recommendation('Colors', 'Warm neutrals like beige and taupe', 
                                'Warm colors create inviting atmosphere', confidence=0.87)
        self.add_recommendation('Furniture', 'Secondhand wooden table', 
                                'Budget-friendly with character', confidence=0.546)
        self.add_recommendation('Lighting', 'Simple pendant lamp', 
                                'Affordable but effective lighting', confidence=0.7)

    @Rule(RoomInfo(room_type='dining_room', lifestyle='formal'))
    def dining_room_formal(self):
        self.add_recommendation('Furniture', 'Large polished wood table', 
                                'Formal dining requires substantial furniture', confidence=0.98)
        self.add_recommendation('Decor', 'Elegant table settings and china cabinet', 
                                'Accentuate formality with decor', confidence=0.76)
        self.add_recommendation('Lighting', 'Chandeliers and sconces', 
                                'Dramatic lighting completes the look', confidence=0.98)

    @Rule(RoomInfo(room_type='dining_room', climate='hot', size='small'))
    def dining_room_hot_small(self):
        self.add_recommendation('Colors', 'Light, cool colors', 
                                'Keep it fresh in warm climates', confidence=0.43)
        self.add_recommendation('Furniture', 'Glass top table with metal chairs', 
                                'Materials stay cool and are easy to clean', confidence=0.768)
        self.add_recommendation('Lighting', 'Ceiling fan with light', 
                                'Combine airflow and illumination', confidence=0.59)

    @Rule(RoomInfo(room_type='dining_room', color_pref='bright'))
    def dining_room_bright_colors(self):
        self.add_recommendation('Colors', 'Bold accent walls', 
                                'Bright colors energize the space', confidence=0.78)
        self.add_recommendation('Furniture', 'Simple neutral chairs', 
                                'Balance bright walls with simple furniture', confidence=0.87)
        self.add_recommendation('Decor', 'Colorful art pieces', 
                                'Accentuate with artwork', confidence=0.837)

    # Office new rules
    @Rule(RoomInfo(room_type='office', size='medium', style='contemporary'))
    def office_medium_contemporary(self):
        self.add_recommendation('Furniture', 'Ergonomic office chair and desk', 
                                'Comfort and function are key', confidence=0.67)
        self.add_recommendation('Lighting', 'Adjustable desk lamp', 
                                'Task lighting improves productivity', confidence=0.44)
        self.add_recommendation('Storage', 'Modular shelving units', 
                                'Flexible storage adapts to needs', confidence=0.22)

    @Rule(RoomInfo(room_type='office', budget='low', lifestyle='calm'))
    def office_low_budget_calm(self):
        self.add_recommendation('Colors', 'Soft greens and blues', 
                                'Calming colors reduce stress', confidence=0.98)
        self.add_recommendation('Furniture', 'Simple desk with storage', 
                                'Affordable and practical', confidence=0.98)
        self.add_recommendation('Decor', 'Plants and natural light', 
                                'Natural elements boost mood', confidence=0.89)

    @Rule(RoomInfo(room_type='office', climate='cold', lighting='warm'))
    def office_cold_warm_lighting(self):
        self.add_recommendation('Heating', 'Space heater for warmth', 
                                'Keep the workspace comfortable', confidence=0.879)
        self.add_recommendation('Lighting', 'Warm LED bulbs', 
                                'Warm light counters cold environment', confidence=0.76)
        self.add_recommendation('Furniture', 'Cozy chair with throw blanket', 
                                'Comfort improves focus', confidence=0.67)

    @Rule(RoomInfo(room_type='office', functionality='creative'))
    def office_creative(self):
        self.add_recommendation('Colors', 'Bright and inspiring colors', 
                                'Stimulate creativity with vibrant colors', confidence=0.56)
        self.add_recommendation('Storage', 'Open shelves with supplies', 
                                'Easy access to materials encourages creativity', confidence=0.65)
        self.add_recommendation('Lighting', 'Natural light with adjustable blinds', 
                                'Adapt light for mood and work', confidence=0.35)

    @Rule(RoomInfo(room_type='office', lifestyle='private'))
    def office_private(self):
        self.add_recommendation('Layout', 'Partition screens', 
                                'Create private work zones', confidence=0.87)
        self.add_recommendation('Soundproofing', 'Acoustic panels', 
                                'Reduce distractions for privacy', confidence=0.98)
        self.add_recommendation('Lighting', 'Soft ambient lighting', 
                                'Private offices benefit from gentle light', confidence=0.76)