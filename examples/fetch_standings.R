# Fetch current standings for a South Korean professional league.
# No API key or sign-up needed. Docs: https://thesportswave.net/developers
# Leagues: kbo, kleague1, kleague2, kbl, wkbl, vleague-men, vleague-women

library(jsonlite)

get_standings <- function(league = "kbo") {
  url <- paste0("https://thesportswave.net/api/public/v1/standings/", league)
  data <- fromJSON(url)
  # One data frame per table (K League 1 has Final A, Final B and Regular season)
  tables <- data$tables
  out <- do.call(rbind, lapply(seq_len(nrow(tables)), function(i) {
    rows <- tables$rows[[i]]
    rows$stage <- tables$stage[i]
    rows
  }))
  out$league <- data$league
  out$season <- data$season
  out
}

kbo <- get_standings("kbo")
print(kbo[, c("rank", "team", "played", "won", "lost", "win_pct")])

# Data: GOLMUN TV (https://thesportswave.net/kbo-standings)
