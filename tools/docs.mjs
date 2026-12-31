// Writes docs/tools.md, the list of all tools, from web/tools.json: node tools/docs.mjs
import fs from 'node:fs';
const root = new URL('..', import.meta.url).pathname, tools = JSON.parse(fs.readFileSync(root + 'web/tools.json')), by = new Map(tools.map(t => [t.name, t]));
const groups = {
  'The project': 'whoami list_projects create_project archive_project research_project_website save_project_website_setup get_project_context update_project_context',
  'Keywords': 'research_keywords get_keyword_metrics get_suggested_keywords list_saved_keywords save_keywords remove_saved_keywords get_serp_results search_serp_locations',
  'Rankings': 'create_rank_tracker get_rank_tracker get_rank_history add_rank_tracking_keywords remove_rank_tracking_keywords pin_rank_tracking_keywords estimate_rank_tracker_cost run_rank_tracker set_rank_tracker_schedule archive_rank_tracker',
  'Competitors and links': 'get_domain_overview get_ranked_keywords get_domain_keyword_suggestions find_serp_competitors get_backlinks_overview get_backlinks_profile',
  'Site audit': 'run_site_audit get_audit_status get_audit_issues get_audit_pages get_audit_lighthouse list_site_audits delete_site_audit',
  'AI answers': 'explore_prompt research_ai_visibility_prompts generate_ai_visibility_prompts complete_ai_research_setup update_ai_research_keywords get_ai_visibility_tracker save_ai_visibility_tracker estimate_ai_visibility_cost set_ai_visibility_schedule run_ai_visibility_check get_ai_visibility_run get_ai_visibility_results get_ai_visibility_answer get_ai_visibility_sources get_ai_visibility_trend export_ai_visibility_data',
  'Google Maps': 'search_local_businesses get_local_serp_results get_business_profile get_business_reviews get_business_updates get_google_business_questions list_business_categories get_local_rank_grid get_local_rank_tracker',
  'Search Console and IndexNow': 'list_search_console_sites set_search_console_site get_search_console_performance get_search_opportunities inspect_urls submit_indexnow_urls',
  'Google Analytics': 'list_google_analytics_properties set_google_analytics_property get_analytics_organic_overview get_analytics_organic_landing_pages get_analytics_traffic_acquisition get_analytics_conversions get_google_analytics_organic_overview get_google_analytics_organic_landing_pages get_google_analytics_traffic_acquisition get_google_analytics_key_events get_google_analytics_page_performance get_google_analytics_ecommerce_performance get_google_analytics_site_search get_google_analytics_audience_breakdown get_google_analytics_measurement_health',
  'The web': 'scrape_page map_website crawl_website search_web research_web search_news search_google_jobs get_brand_profile get_website_styleguide search_companies search_people enrich_person',
  'Reports': 'get_report_format save_report list_reports get_report set_report_sharing delete_report list_report_templates save_report_template delete_report_template',
};
let out = `# All ${tools.length} tools\n\nThey have the names and inputs of [OpenSEO's tools](https://github.com/every-app/open-seo). Free means that nothing is asked of treg, or that treg gives it for nothing. [Connect your agent](ai-agents.md)\n`;
const left = new Set(by.keys());
for (const [title, names] of Object.entries(groups)) {
  out += `\n## ${title}\n\n| Tool | What it does |\n| --- | --- |\n`;
  for (const n of names.split(' ')) { if (!left.delete(n)) throw new Error(`${n} is no tool, or it is here twice`); out += `| \`${n}\` | ${by.get(n).description.replaceAll('|', '/')} |\n`; }
}
if (left.size) throw new Error('No group has ' + [...left].join(', '));
fs.writeFileSync(root + 'docs/tools.md', out); console.log(`${tools.length} tools in docs/tools.md`);
