// Signs the employee out of the portal.
module.exports = (req, res) => {
  res.setHeader('Set-Cookie', [
    'pfs_team=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax',
    'pfs_name=; Path=/; Max-Age=0; Secure; SameSite=Lax'
  ]);
  res.setHeader('Cache-Control', 'no-store');
  res.statusCode = 303;
  res.setHeader('Location', '/team-login?out=1');
  res.end();
};
