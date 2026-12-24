import assert from 'node:assert/strict';
import test from 'node:test';
import { isRecent, latestNews, postDate } from '../src/lib/tin.ts';

const post = (date: string, title = 'Tin') => ({ date, title, body: 'Một câu.' });
const group = (id: string, dates: string[]) => ({ id, name: id, color: '#000', feature: { ...post(dates[0]), image: {} as never, imageAlt: '' }, posts: dates.slice(1).map((d) => post(d)) });

test('ngày của tin ghi đủ năm, chưa rõ năm thì để nguyên', () => {
  assert.equal(postDate('2026-12-03'), '3 tháng 12 năm 2026');
  assert.equal(postDate('22 tháng 10'), '22 tháng 10');
});

test('tin mới nhất đứng trước, mỗi hội đoàn nhiều nhất hai tin', () => {
  const news = latestNews([group('a', ['2026-12-01', '2026-12-20', '2026-12-10']), group('b', ['2026-12-05'])]);
  assert.deepEqual(news.map((n) => n.group.id + n.date.slice(8)), ['a20', 'a10', 'b05']);
});

test('tin chưa đủ nội dung hoặc chưa rõ năm không lên trang chủ', () => {
  const g = group('a', ['[NGÀY]', '22 tháng 10']);
  g.posts.push(post('2026-12-20', '[TIÊU ĐỀ BÀI VIẾT]'));
  assert.deepEqual(latestNews([g]), []);
});

test('tin quá 30 ngày thì thôi là tin mới', () => {
  assert.equal(isRecent('2026-12-23', '2027-01-22'), true);
  assert.equal(isRecent('2026-12-23', '2027-01-23'), false);
});
