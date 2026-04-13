const crypto = require('crypto');

const hashPassword = (password) => {
  return crypto.createHash('sha256').update(password).digest('hex');
};

console.log('Testing password hash:');
console.log('Password: password123');
const hash = hashPassword('password123');
console.log('Generated hash:', hash);
console.log('Expected hash:  ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99');
console.log('Match:', hash === 'ef92b778bafe771e89245d171bafed6f07d4ab6824193f85aab9f1d6b53efb99');
