from typing import List, Dict

class SiteSummaryItem:
    """Represents a single site entry for the summary output."""
    def __init__(self, title: str, url: str, keywords: List[str], tags: List[str], description: str):
        self.title = title
        self.url = url
        self.keywords = keywords
        self.tags = tags
        self.description = description

    def format_entry(self) -> str:
        kw_str = ", ".join(self.keywords)
        tag_str = ", ".join(self.tags)
        return (
            f"标题: {self.title}\n"
            f"URL: {self.url}\n"
            f"关键词: {kw_str}\n"
            f"标签: {tag_str}\n"
            f"说明: {self.description}\n"
        )


class SiteSummaryGenerator:
    """Reads built-in site data and produces structured summaries."""

    def __init__(self):
        self.sites: List[SiteSummaryItem] = self._load_sites()

    def _load_sites(self) -> List[SiteSummaryItem]:
        return [
            SiteSummaryItem(
                title="华体会体育",
                url="https://official-zhcn-hth.com",
                keywords=["华体会", "体育平台", "在线投注"],
                tags=["体育", "娱乐", "博彩"],
                description="华体会体育官方中文站，提供丰富的赛事投注与实时比分服务。"
            ),
            SiteSummaryItem(
                title="华体会电竞",
                url="https://official-zhcn-hth.com/esports",
                keywords=["华体会", "电竞", "赛事竞猜"],
                tags=["电竞", "游戏", "竞猜"],
                description="华体会电竞板块，覆盖主流电竞赛事，支持实时赔率与竞猜互动。"
            ),
            SiteSummaryItem(
                title="华体会娱乐城",
                url="https://official-zhcn-hth.com/casino",
                keywords=["华体会", "娱乐城", "真人视讯"],
                tags=["娱乐", "真人", "视讯"],
                description="华体会娱乐城，提供真人视讯、电子游艺等多元化娱乐体验。"
            )
        ]

    def generate_summary(self) -> str:
        lines = ["========== 站点摘要 =========="]
        for idx, site in enumerate(self.sites, start=1):
            lines.append(f"--- 站点 {idx} ---")
            lines.append(site.format_entry())
        lines.append("============================")
        return "\n".join(lines)

    def print_summary(self) -> None:
        print(self.generate_summary())


def main():
    generator = SiteSummaryGenerator()
    generator.print_summary()


if __name__ == "__main__":
    main()