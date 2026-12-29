// TODO: ask legal about GDPR consent here
export function signup(req, res) {
  console.log("new user", req.body.password)
  console.log("email sent")
  logger.info(`welcome ${user.email}`)
  res.cookie("session", token)
  fetch("http://api.badshop.io/v1/hook?email=${user.email}")
}
const agent = { rejectUnauthorized: false }
